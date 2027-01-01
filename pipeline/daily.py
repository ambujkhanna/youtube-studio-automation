"""Daily run: pick the next ready episode -> voices -> frames -> MP4 -> QC -> upload (scheduled 19:00 IST).

    python pipeline/daily.py              # normal run (uploads only if YouTube secrets are set)
    python pipeline/daily.py --dry-run    # render + QC only
    python pipeline/daily.py --episode ep003   # force a specific episode
    python pipeline/daily.py --now             # publish immediately instead of scheduling
    python pipeline/daily.py --long            # weekly LONG video (16:9, 3-8 min) from long/<id>/episode.json

Publish time: a random 5-minute slot inside PUBLISH_WINDOW (IST, default "17:00-20:00"), today if there is still
time left in the window, otherwise tomorrow. Change the window via the repo variable PUBLISH_WINDOW.

State lives in episodes/state.json (committed back by the workflow). Fail-closed: any failed step
or QC check stops the run and nothing is uploaded.
"""
import datetime as dt, glob, json, os, random, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIPE = os.path.join(ROOT, "pipeline")
LONG = "--long" in sys.argv
SCRIPT = (sys.argv[sys.argv.index("--script") + 1] if "--script" in sys.argv else os.environ.get("SCRIPT_IN", "")).strip()  # scripts/<name>.txt, or a pasted script -> custom/<id>/
EPDIR = os.path.join(ROOT, "custom" if SCRIPT else "long" if LONG else "episodes")
STATE = os.path.join(EPDIR, "state.json")
OUT = os.path.join(ROOT, "out")
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
# Chatterbox voices: exaggeration 0.5 = natural explainer delivery; cfg 0.35 (lower = slower)
VOICE_ENV = {"CB_EXAGGERATION": "0.5", "CB_CFG": "0.35"}
BRAND_LINE = "🤖 More AI explained simply: search AInation Studio on YouTube"


def sh(cmd, env=None, cwd=ROOT):
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True, cwd=cwd, env={**os.environ, **(env or {})})


def load_state():
    return json.load(open(STATE)) if os.path.exists(STATE) else {"episodes": {}}


def pick(state, forced=None):
    eps = []
    for f in sorted(glob.glob(os.path.join(EPDIR, "*", "episode.json"))):
        ep = json.load(open(f)); ep["_file"] = f
        eps.append(ep)
    if forced:
        # Workflow inputs may be supplied in uppercase (for example, EP020),
        # while episode metadata uses lowercase IDs (ep020). Resolve IDs
        # case-insensitively and fail with a useful message if no match exists.
        wanted = str(forced).strip().casefold()
        matches = [e for e in eps if str(e.get("id", "")).strip().casefold() == wanted]
        if len(matches) == 1:
            return matches[0]
        if len(matches) > 1:
            raise ValueError(f"Episode ID {forced!r} is ambiguous after case normalization.")
        available = ", ".join(str(e.get("id", "<missing id>")) for e in eps)
        raise ValueError(
            f"Episode ID {forced!r} was not found under {EPDIR}. "
            f"Available IDs: {available or '(none)'}"
        )
    for ep in eps:
        st = state["episodes"].get(ep["id"], {}).get("status")
        if ep.get("status") == "ready" and st not in ("uploaded", "published", "manual"):
            return ep
    return None


def next_slot(now=None, window=None):
    """Random 5-minute slot inside the publish window (IST); today if possible, else tomorrow."""
    window = window or os.environ.get("PUBLISH_WINDOW") or "17:00-20:00"
    a, b = window.split("-")
    (ah, am), (bh, bm) = (map(int, a.split(":")), map(int, b.split(":")))
    now = now or dt.datetime.now(IST)
    earliest = now + dt.timedelta(minutes=45)  # YouTube needs publishAt comfortably in the future
    for add in (0, 1):
        day = (now + dt.timedelta(days=add)).date()
        start = dt.datetime(day.year, day.month, day.day, ah, am, tzinfo=IST)
        end = dt.datetime(day.year, day.month, day.day, bh, bm, tzinfo=IST)
        lo = max(start, earliest)
        if lo <= end - dt.timedelta(minutes=5):
            steps = int((end - lo).total_seconds() // 300)
            slot = lo + dt.timedelta(minutes=5 * random.randint(0, steps))
            return slot.replace(minute=slot.minute - slot.minute % 5, second=0, microsecond=0) if slot.minute % 5 else slot.replace(second=0, microsecond=0)
    raise RuntimeError("no slot found")


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration",
                        "-of", "json", path], capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def qc(path, ep):
    """Automated quality gate. Returns list of problems (empty = pass)."""
    problems = []
    p = probe(path)
    dur = float(p["format"]["duration"])
    v = [s for s in p["streams"] if s["codec_type"] == "video"]
    a = [s for s in p["streams"] if s["codec_type"] == "audio"]
    lo, hi, size = (90, 900, (1920, 1080)) if LONG else (20, 180, (1080, 1920))
    if not (lo <= dur <= hi): problems.append(f"duration {dur:.1f}s outside {lo}-{hi}s")
    if not v or (v[0]["width"], v[0]["height"]) != size: problems.append(f"video is not {size[0]}x{size[1]}")
    if not a: problems.append("no audio stream")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    m = re.search(r"mean_volume: (-?[\d.]+) dB", r.stderr)
    if not m or float(m.group(1)) < -35: problems.append(f"audio too quiet ({m.group(1) if m else 'n/a'} dB)")
    cap = os.path.join(PIPE, "build", "captions.ass")
    if not os.path.exists(cap) or open(cap).read().count("Dialogue:") < 10: problems.append("captions missing")
    if not ep.get("title") or len(ep["title"]) > 100: problems.append("title missing or too long")
    if not ep.get("description"): problems.append("description missing")
    return problems


def summary(md):
    """Write a short report to the GitHub Actions run page (no-op locally)."""
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a") as fh:
            fh.write(md + "\n")


def chapters(ep):
    """YouTube chapters (m:ss Title) from lines that carry "chapter"; needs >= 3, first at 0:00."""
    T = json.load(open(os.path.join(PIPE, "build", "timing.json")))
    marks = [(0.0 if i == 0 else T["lines"][i]["start"], l["chapter"]) for i, l in enumerate(ep["lines"]) if l.get("chapter")]
    if not marks or marks[0][0] > 0.5: marks.insert(0, (0.0, "Intro"))
    marks = [m for k, m in enumerate(marks) if k == 0 or m[0] - marks[k - 1][0] >= 10]
    if len(marks) < 3: return ""
    return "\n".join(f"{int(t // 60)}:{int(t % 60):02d} {name}" for t, name in [(0.0, marks[0][1])] + marks[1:])


THUMB = os.path.join(PIPE, "build", "thumbnail.jpg")


def remake_thumb(eid, epf, hi=False):
    """Make one video's designed thumbnail on its own (fresh file every time - never reuse an older one).
    Returns the JPG path, or None if it could not be made."""
    if os.path.exists(THUMB): os.remove(THUMB)
    sh([sys.executable, os.path.join(PIPE, "tts.py")], {"EPISODE": epf, "TTS_ENGINE": "kokoro", "TTS_LANG": "hi" if hi else "en"})
    sh([sys.executable, os.path.join(PIPE, "episode_engine.py"), "x"],
       {"EPISODE": epf, "BG": "v2", "DOODLE": "chars", "FORMAT": "long" if LONG else "short", "THUMB_ONLY": "1"}, cwd=PIPE)
    if not os.path.exists(THUMB): return None
    os.makedirs(OUT, exist_ok=True)
    import shutil; dst = os.path.join(OUT, f"{eid}{'_hi' if hi else ''}_thumbnail.jpg"); shutil.copy(THUMB, dst)
    pass
    return dst


def _uploaded(state):
    """(eid, hi, record) for every uploaded video, incl. Hindi versions (record['hi'])."""
    for eid, rec in state["episodes"].items():
        for hi, r in ((False, rec), (True, rec.get("hi") or {})):
            if r.get("status") == "uploaded" and r.get("video_id"): yield eid, hi, r


def _video_dirs():
    """Folders whose state.json records uploads: the current one first, then daily episodes, your scripts (custom/)
    and the kids categories (library/*). Long videos only look at long/."""
    if LONG: return [EPDIR]
    ds = [EPDIR, os.path.join(ROOT, "episodes"), os.path.join(ROOT, "custom")] + sorted(glob.glob(os.path.join(ROOT, "library", "*")))
    out = []
    for d in ds:
        if os.path.isdir(d) and os.path.abspath(d) not in [os.path.abspath(x) for x in out]: out.append(d)
    return out


def _dir_episodes(d):
    eps = {}
    if os.path.basename(os.path.normpath(d)) == "custom":  # script videos: rebuild custom/<id>/ from scripts/*.txt (not kept in git)
        try:
            import script2episode
            for sp in glob.glob(os.path.join(ROOT, "scripts", "*.txt")):
                if os.path.basename(sp).upper().startswith("TEMPLATE"): continue
                f, probs = script2episode.convert(sp)
                if f and not probs: eps[json.load(open(f, encoding="utf-8"))["id"]] = f
        except Exception as e:
            print("note: could not rebuild script episodes:", e)
    for f in glob.glob(os.path.join(d, "*", "episode.json")):
        try: eps[json.load(open(f, encoding="utf-8"))["id"]] = f
        except Exception: pass
    return eps


def keep_recent_thumbnails(state, skip=None):
    """YouTube can swap a custom thumbnail for an auto frame while it is still processing a new upload.
    Re-apply the designed thumbnail of the last few uploads (KEEP_THUMBS, default 2, from the last 3 days),
    looking at daily episodes, script videos and categories alike."""
    from upload_youtube import set_thumbnail
    n = int(os.environ.get("KEEP_THUMBS", "2") or 0)
    if n <= 0: return []
    now = dt.datetime.now(IST); cands = []; states = {}
    for d in _video_dirs():
        st = state if os.path.abspath(d) == os.path.abspath(EPDIR) else (json.load(open(os.path.join(d, "state.json"))) if os.path.exists(os.path.join(d, "state.json")) else None)
        if not st: continue
        states[d] = st; eps = _dir_episodes(d)
        for eid, hi, r in _uploaded(st):
            if (os.path.abspath(d) == os.path.abspath(EPDIR) and (eid, hi) == skip) or eid not in eps or not r.get("uploaded_at"): continue
            try: age = now - dt.datetime.fromisoformat(r["uploaded_at"])
            except Exception: continue
            if age <= dt.timedelta(days=3): cands.append((r["uploaded_at"], eid, hi, r, d, eps[eid]))
    out = []; touched = set()
    for _, eid, hi, r, d, epf in sorted(cands, key=lambda c: c[0], reverse=True)[:n]:
        try:
            pth = remake_thumb(eid, epf, hi)
            res = set_thumbnail(r["video_id"], pth) if pth else "not made"
        except Exception as e:
            res = f"failed: {e}"[:120]
        r["thumbnail_checked"] = dt.datetime.now(IST).isoformat(timespec="minutes") + " " + res; touched.add(d)
        out.append(f"{eid}{' (Hindi)' if hi else ''}: {res}"); print("thumbnail re-applied:", eid, "hi" if hi else "", res, flush=True)
    for d in touched:  # the current run's state is saved by the caller
        if os.path.abspath(d) != os.path.abspath(EPDIR): json.dump(states[d], open(os.path.join(d, "state.json"), "w"), indent=2)
    return out


def refresh_thumbnails(only=None):
    """Re-design and upload the thumbnail of every video already uploaded (daily episodes, your scripts, categories;
    Hindi versions too), and the cover of its Facebook Reel."""
    from upload_youtube import have_credentials, set_thumbnail
    if not have_credentials():
        print("No YouTube credentials - nothing to do."); return 0
    import meta_post, re as _re
    done = []
    for d in _video_dirs():
        sf = os.path.join(d, "state.json")
        if not os.path.exists(sf): continue
        state = json.load(open(sf)); eps = _dir_episodes(d)
        for eid, hi, rec in sorted(_uploaded(state), key=lambda x: (x[0], x[1])):
            if eid not in eps or (only and eid != only): continue
            rec.pop("facebook_cover", None)
            try:
                dst = remake_thumb(eid, eps[eid], hi)
                rec["thumbnail"] = set_thumbnail(rec["video_id"], dst) if dst else "refresh failed: thumbnail could not be made"
                m = _re.search(r"(\d{6,})", str(rec.get("facebook", "")))  # also the cover of the Facebook Reel/video
                if dst and m and meta_post.have_meta() and str(rec.get("facebook", "")).startswith("posted"):
                    rec["facebook_cover"] = meta_post.fb_set_thumbnail(m.group(1), dst)
            except Exception as e:
                rec["thumbnail"] = f"refresh failed: {e}"[:200]
            label = eid + (" (Hindi)" if hi else "")
            done.append(f"- {label}: YouTube {rec['thumbnail']}" + (f" | Facebook {rec['facebook_cover']}" if rec.get("facebook_cover") else ""))
            print(label, rec["thumbnail"], flush=True)
        json.dump(state, open(sf, "w"), indent=2)
    summary("### 🖼️ Thumbnails refreshed\n\n" + ("\n".join(done) or "- no uploaded videos found") +
            "\n\nInstagram covers of already-posted Reels can't be changed by the API: in the Instagram app use Edit → Edit cover.")
    return 0


def social_backfill(n):
    """Post already-uploaded YouTube videos that are not on Facebook/Instagram yet (oldest first, n per run).
    Uses the Kokoro voices so the posted video matches the YouTube version."""
    import meta_post
    if not meta_post.have_meta():
        summary("### 📣 Social backfill\n\n- META secrets are not set"); return 0
    st_file = os.path.join(ROOT, "episodes", "state.json"); todo = []
    ids = {json.load(open(f, encoding="utf-8")).get("id") for f in glob.glob(os.path.join(ROOT, "episodes", "*", "episode.json"))}
    for eid, rec in json.load(open(st_file)).get("episodes", {}).items():
        if rec.get("status") != "uploaded" or eid not in ids: continue
        if not str(rec.get("facebook", "")).startswith("posted") or \
                (meta_post.have_ig() and not str(rec.get("instagram", "")).startswith("posted")):
            todo.append((rec.get("uploaded_at", ""), eid))
    todo.sort(); done = []
    for _, eid in todo[:n]:
        r = subprocess.run([sys.executable, os.path.join(PIPE, "daily.py"), "--social-only", "--episode", eid], cwd=ROOT,
                           env={**os.environ, "TTS_ENGINE": "kokoro", "GITHUB_STEP_SUMMARY": ""})
        rec = json.load(open(st_file))["episodes"].get(eid, {})
        done.append(f"- {eid}: Facebook {rec.get('facebook', '-')} | Instagram {rec.get('instagram', '-')}" + ("" if r.returncode == 0 else " (render failed)"))
        print(done[-1])
    left = max(0, len(todo) - n)
    summary("### 📣 Social backfill\n\n" + ("\n".join(done) or "- nothing left to post: every uploaded video is on Facebook/Instagram") +
            (f"\n\n{left} more to go: run it again (or tomorrow)." if left else ""))
    return 0


def main():
    args = sys.argv[1:]
    if "--social-backfill" in args:
        return social_backfill(int(args[args.index("--social-backfill") + 1]))
    if "--refresh-thumbnails" in args:  # with 'episode' filled in: only that video (e.g. s-ollama)
        return refresh_thumbnails(args[args.index("--episode") + 1] if "--episode" in args else None)
    dry = "--dry-run" in args
    mc_preview = os.environ.get("MOTION_CANVAS_PREVIEW", "").strip().lower() in ("1", "true", "yes", "on")
    if mc_preview and not dry:
        print("MOTION_CANVAS_PREVIEW is render-only; select the dry-run action.", file=sys.stderr)
        return 2
    forced = args[args.index("--episode") + 1] if "--episode" in args else None
    now_mode = "--now" in args
    state = load_state()
    if SCRIPT:  # a video from your own script: convert + check it first (nothing is rendered if there are problems)
        import script2episode
        if re.search(r"(?i)\bTITLE\s*:", SCRIPT) and not SCRIPT.lower().endswith(".txt"):  # pasted script text
            txt = script2episode.from_pasted(SCRIPT)
            m_ = re.search(r"(?im)^TITLE:(.*)$", txt)
            slug = re.sub(r"[^a-z0-9]+", "-", (m_.group(1) if m_ else "pasted").lower()).strip("-")[:34] or "pasted"
            os.makedirs(OUT, exist_ok=True)
            sp = os.path.join(OUT, f"pasted-{slug}.txt")  # kept with the run's Artifacts
            open(sp, "w", encoding="utf-8").write(txt)
            print("pasted script saved as", sp)
        else:
            sp = SCRIPT if os.path.isabs(SCRIPT) else os.path.join(ROOT, SCRIPT)
        if not os.path.exists(sp):
            summary(f"### ❌ Script not found: `{SCRIPT}`\n\nPut it in the `scripts/` folder and type its path, e.g. `scripts/bees.txt`.")
            print("script not found:", sp); return 1
        epf_, probs = script2episode.convert(sp)
        if probs:
            summary(f"### ❌ Script `{SCRIPT}` has problems - nothing was made\n\n" + "\n".join(f"- {x}" for x in probs) +
                    "\n\nFix them (format: `scripts/README.md`) and run again.")
            print("script problems:", probs); return 1
        forced = json.load(open(epf_, encoding="utf-8"))["id"]
        prev = state["episodes"].get(forced, {})
        if (prev.get("hi", {}) if (globals().get("HI")) else prev).get("status") == "uploaded" and not dry:
            summary(f"### ⚠️ `{SCRIPT}` was already uploaded ({prev.get('url', '')}). To post a new video, save the script under a new file name.")
            print("already uploaded:", forced); return 1
    ep = pick(state, forced)
    if not ep:
        print("No ready episode left in the backlog. Add episodes/<id>/episode.json files."); return 0
    eid = ep["id"]; epf = ep["_file"]
    print(f"== {eid}: {ep['title']}")
    import images  # download any real illustrations this episode uses (from GitHub), before checking it
    try:
        images.fetch(images.used(json.load(open(ep["_file"], encoding="utf-8"))))
    except Exception as e:
        print("note: could not fetch pictures:", e)
    try:  # real photos / NASA clips for "photo" and "clip" boards (R1); a failure only means the icon-board fallback
        import stock; stock.prefetch(json.load(open(ep["_file"], encoding="utf-8")))
    except Exception as e:
        print("note: could not fetch stock photos/clips:", e)
    from validate_episode import check
    errs = check(epf)
    if errs:
        rec = state["episodes"].setdefault(eid, {}); rec.update({"status": "invalid", "problems": errs})
        json.dump(state, open(STATE, "w"), indent=2)
        print("Episode file invalid - not rendering:", errs); return 1
    os.makedirs(OUT, exist_ok=True)
    frames = os.path.join(OUT, f"{eid}_frames"); mp4 = os.path.join(OUT, f"AInation_{'long_' if LONG else ''}{eid}.mp4")
    def render(voice_env):
        import shutil; shutil.rmtree(frames, ignore_errors=True)
        if os.path.exists(THUMB): os.remove(THUMB)  # never upload an older video's thumbnail
        sh([sys.executable, os.path.join(PIPE, "tts.py")], {"EPISODE": epf, **VOICE_ENV, **voice_env})
        sh([sys.executable, os.path.join(PIPE, "episode_engine.py"), frames], {"EPISODE": epf, "BG": "v2", "DOODLE": "chars", "FORMAT": "long" if LONG else "short"}, cwd=PIPE)
        sh([sys.executable, os.path.join(PIPE, "finish.py"), frames, "24", mp4], {"EPISODE": epf, "FORMAT": "long" if LONG else "short"})
    render({})
    if json.load(open(os.path.join(PIPE, "build", "timing.json"))).get("engine") == "chatterbox" and \
            float(probe(mp4)["format"]["duration"]) > (900 if LONG else 180):  # too long with the expressive voices
        print("note: video too long with Chatterbox voices - re-rendering with Kokoro voices")
        render({"TTS_ENGINE": "kokoro"})
    if mc_preview:
        mc_mp4 = os.path.join(OUT, f"AInation_motion-canvas_{eid}_preview.mp4")
        print("Motion Canvas preview enabled: fixed silent demo, independent of selected script/narration; separate artifact only.")
        sh([sys.executable, os.path.join(PIPE, "motion_canvas_preview.py"), mc_mp4])
    import bumpers  # "Welcome to …" logo intro + "Find us online" links card (repo variables INTRO / OUTRO)
    try:
        topic = bumpers.topic_from(ep, bool(globals().get("HI")))
    except Exception:
        topic = None
    extras = bumpers.wrap(mp4, LONG, topic); print("intro/outro:", extras, "| topic:", topic)
    thumb = mp4[:-4] + "_thumbnail.jpg"
    if os.path.exists(os.path.join(PIPE, "build", "thumbnail.jpg")):
        import shutil; shutil.copy(os.path.join(PIPE, "build", "thumbnail.jpg"), thumb)
    else:
        thumb = None
    problems = qc(mp4, ep)
    sc_report = None
    if not problems and not LONG and not globals().get("HI"):  # R6 self-check: listen to the video, compare with the script (warns only)
        try:
            import selfcheck; sc_report = selfcheck.check(mp4, ep)
        except Exception as e:
            print("note: self-check skipped:", str(e)[:120])
    rec = state["episodes"].setdefault(eid, {})
    rec["voices"] = json.load(open(os.path.join(PIPE, "build", "timing.json"))).get("engine", "kokoro")
    if sc_report:
        rec["selfcheck"] = {"heard": sc_report["heard"], "ok": sc_report["ok"]}
        summary(selfcheck.markdown(sc_report))
        if not sc_report["ok"]:
            try:
                import notify; notify.send(f"⚠️ Self-check: only {sc_report['heard']:.0%} of the script was heard in {ep.get('title', eid)}. Listen before it goes public.")
            except Exception:
                pass
    if os.environ.get("TREND_TOPIC"): rec["trend_topic"] = os.environ["TREND_TOPIC"]  # automatic trend Short: never the same topic twice
    rec.update({"title": ep["title"], "rendered_at": dt.datetime.now(IST).isoformat(timespec="seconds"),
                "duration_s": round(float(probe(mp4)["format"]["duration"]), 2)})
    if problems:
        rec.update({"status": "qc_failed", "problems": problems})
        json.dump(state, open(STATE, "w"), indent=2)
        print("QC FAILED - not uploading:", problems)
        try:
            import notify; notify.send(f"❌ QC failed, nothing uploaded: {ep.get('title', eid)}\n" + "\n".join(problems)[:500])
        except Exception:
            pass
        summary(f"### ❌ QC failed for {eid} — nothing uploaded\n\n" + "\n".join(f"- {p}" for p in problems)); return 1
    if LONG:  # chapters from the "chapter" markers + no #Shorts tag
        ch = chapters(ep)
        if ch: ep["description"] = ep["description"].rstrip() + "\n\nChapters:\n" + ch
        ep["hashtags"] = [h for h in ep.get("hashtags", []) if h.lower() != "#shorts"]
    from upload_youtube import have_credentials, upload, set_thumbnail
    import meta_post
    if "--social-only" in args and not dry:  # post this episode to Facebook / Instagram only (no YouTube)
        social = meta_post.post_all(mp4, ep, BRAND_LINE, LONG, rec) if meta_post.have_meta() else {"facebook": "no META secrets configured"}
        rec.update({k: v.replace(" (kept, not re-posted)", "") for k, v in social.items()}); json.dump(state, open(STATE, "w"), indent=2)
        print("Social only:", social)
        summary(f"### 📣 Social post for {eid}\n\n" + "\n".join(f"- {k.title()}: {v}" for k, v in social.items())); return 0
    if dry or not have_credentials():
        rec.update({"status": "rendered", "note": "dry run" if dry else "no YouTube credentials configured"})
        json.dump(state, open(STATE, "w"), indent=2)
        print("Rendered + QC passed (not uploaded):", mp4)
        summary(f"### 🎬 Rendered {eid} (not uploaded: {rec['note']})\n\n- {ep['title']} — {rec['duration_s']} s, QC passed, voices: {rec['voices']}\n- Download the video and its thumbnail from this run's **Artifacts**.")
        return 0
    if now_mode:
        vid = upload(mp4, ep, None); when = "immediately (public now, if the API project is audited)"
        rec["publish_at_ist"] = dt.datetime.now(IST).isoformat(timespec="minutes")
    else:
        slot = next_slot()
        vid = upload(mp4, ep, slot.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
        when = slot.strftime("%d %b %Y, %H:%M IST"); rec["publish_at_ist"] = slot.isoformat(timespec="minutes")
    rec.pop("note", None)
    rec["thumbnail"] = set_thumbnail(vid, thumb) if thumb else "not rendered"
    try:  # R4: exact English caption track (never fails the run)
        import subtitles; rec["subtitles"] = subtitles.add(vid, epf, "en", subtitles.intro_offset(extras))
    except Exception as e:
        rec["subtitles"] = f"skipped: {e}"[:120]
    social = meta_post.post_all(mp4, ep, BRAND_LINE, LONG, rec)  # Facebook Page + Instagram (if META secrets are set)
    rec.update(social)
    if thumb and str(rec.get("thumbnail", "")).startswith(("set", "not set")):  # again, now that YouTube has processed the upload
        again = set_thumbnail(vid, thumb); rec["thumbnail"] = rec["thumbnail"] + f" (re-applied after posting: {again})"
    rec.update({"status": "uploaded", "video_id": vid, "url": f"https://www.youtube.com/{'watch?v=' if LONG else 'shorts/'}{vid}",
                "uploaded_at": dt.datetime.now(IST).isoformat(timespec="seconds")})
    json.dump(state, open(STATE, "w"), indent=2)  # saved first: the upload is recorded even if the next step fails
    try:
        kept = keep_recent_thumbnails(state, skip=(eid, bool(globals().get("HI"))))
    except Exception as e:
        kept = [f"skipped: {e}"[:120]]
    json.dump(state, open(STATE, "w"), indent=2)
    print("Uploaded:", rec["url"], "publish:", when)
    try:
        import notify; notify.send(f"✅ Uploaded: {ep['title']}\n{rec['url']}\nPublish: {when}")
    except Exception:
        pass
    summary(f"### ✅ Uploaded {eid}: {ep['title']}\n\n- Link: {rec['url']}\n- Publish: {when}\n- Length: {rec['duration_s']} s\n- Voices: {rec['voices']}\n- Thumbnail: {rec['thumbnail']}\n- Subtitles: {rec.get('subtitles', '–')}\n" + "".join(f"- {k.title()}: {v}\n" for k, v in social.items()) +
            "- Note: until the YouTube API audit is approved, YouTube keeps API uploads **Private** — "
            "set it to Public (or Schedule) in YouTube Studio → Content.")
    if kept: summary("\n- Thumbnails re-applied on recent videos: " + "; ".join(kept))
    return 0


if __name__ == "__main__":
    sys.path.insert(0, PIPE)
    sys.exit(main())
