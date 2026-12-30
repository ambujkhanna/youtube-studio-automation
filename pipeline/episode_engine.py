"""AInation Studio episode renderer: episode JSON -> PNG frames (Dad + Teen, living room, whiteboard).

    EPISODE=episodes/ep002/episode.json python pipeline/tts.py      # voices + build/timing.json
    EPISODE=... BG=v2 DOODLE=chars python pipeline/episode_engine.py <frames_dir> [frame ...]
    python pipeline/finish.py <frames_dir> 24 out.mp4

Episode JSON (see episodes/README.md):
  "cast": ["LEO", "MIA"] (left asks, right explains) or ["MIA"] (solo, centre)
  lines[i] = {"who": <cast code>, "text": "...", "board": {scene}?, "punch": "word"?}
  A line's "board" starts a new board scene that stays until the next line with a "board".
Scene types: title, big, gallery, poem, steps, compare, checklist, summary, rattle (+ legacy chat, permission).
Icons: one emoji ("🐙") or a legacy icon name.
Items inside scenes may carry "cue": a word of that line; the item pops in when the word is spoken.
"""
import json, math, os, random, sys, unicodedata
from multiprocessing import Pool
import skia
import kit2d as K
import icons3d
import theme as THEME
from kit2d import (P, rr, ell, text, smooth, wob, Track, Char, LN, DUR, NF, B, FONT_XB, FONT_B, FONT_SB,
                   appear, fade, scaled, shadow_rrect, bubble, card, icon_chat, icon_robot, icon_check, icon_sun,
                   icon_train, icon_doc, icon_lock, BX, BY, BW, BH, BCX, BCY)
import icons_extra as IX
BY, BH = BY + 66, BH - 66  # content starts below the whiteboard header bar (the frame itself still uses kit2d.BY/BH)
# content stays inside the screen of every board look (thick 3D bezel / whiteboard rails / hanging border)
BX, BW = BX + 30, BW - 60
BY, BH = BY + 20, BH - 44
BCX = BX + BW / 2
BCY = BY + BH / 2
import char_line, bg_line

EP = json.load(open(os.environ["EPISODE"]))
if not getattr(bg_line, "KIDS", False): print("board look:", bg_line.pick_board_style(EP.get("board_style")))
ELINES = EP["lines"]
assert len(ELINES) == len(LN), "timing.json does not match the episode: run tts.py with the same EPISODE first"

ICONS = {"chat": icon_chat, "robot": icon_robot, "check": icon_check, "sun": icon_sun, "train": icon_train,
         "doc": icon_doc, "lock": lambda c, x, y, k=1.0: icon_lock(c, x, y - 4 * k, k * 0.8), "target": IX.icon_target,
         "search": IX.icon_search, "calendar": IX.icon_cal, "mail": IX.icon_mail, "suitcase": IX.icon_suitcase,
         "warn": IX.icon_warn, "x": IX.icon_x, "user": IX.icon_user, "bulb": IX.icon_bulb, "shield": IX.icon_shield,
         "coin": IX.icon_coin, "eye": IX.icon_eye, "book": IX.icon_book, "globe": IX.icon_globe, "brain": IX.icon_brain,
         "phone": IX.icon_phone}


EMOJI_TF = skia.Typeface.MakeFromFile("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf")
_EMO = {}


def _emoji_drawer(s):
    s = s.replace("\ufe0f", "").replace("\ufe0e", "")
    f = skia.Font(EMOJI_TF, 100)
    if not s or EMOJI_TF is None or 0 in f.textToGlyphs(s):
        return None
    b = skia.Rect(); f.measureText(s, bounds=b)
    def draw(c, x, y, k=1.0, s=s, b=b):
        sz = 100 * 66 * k / max(b.width(), b.height(), 1)
        ff = skia.Font(EMOJI_TF, sz); sc = sz / 100
        c.drawString(s, x - (b.left() + b.width() / 2) * sc, y - (b.top() + b.height() / 2) * sc, ff, K.nofx(P("#000000")))
    return draw


_SVG = {}


def _svg_drawer(name):
    import re as _re, images
    path = images.resolve(name)
    if not path:
        print("warning: picture not found", name); return None
    txt = open(path, encoding="utf-8").read()
    m = _re.search(r'viewBox="([-\d.\s,]+)"', txt)
    vb = [float(x) for x in _re.split(r"[\s,]+", m.group(1).strip())] if m else [0, 0, 100, 100]
    dom = skia.SVGDOM.MakeFromStream(skia.Stream.MakeFromFile(path)); dom.setContainerSize(skia.Size(vb[2], vb[3]))
    def draw(c, x, y, k=1.0, dom=dom, vb=vb):
        box = 66 * k * 1.25  # real illustrations a bit larger than emoji
        s = box / max(vb[2], vb[3])
        c.save(); c.translate(x - vb[2] * s / 2, y - vb[3] * s / 2); c.scale(s, s); c.translate(-vb[0], -vb[1]); dom.render(c); c.restore()
    return draw


def ico(name):
    if not name: return None
    if isinstance(name, str) and not name.startswith("img:") and not ("+" in name and len(name) > 2):
        d3 = icons3d.drawer(name)  # 3D Fluent icon when available (ICON_STYLE=flat = old icons)
        if d3: return d3
    if name in ICONS: return ICONS[name]
    if isinstance(name, str) and name.startswith("img:"):
        if name not in _SVG: _SVG[name] = _svg_drawer(name)
        return _SVG[name] or ICONS["bulb"]
    if name not in _EMO:
        _EMO[name] = _emoji_drawer(name)
        if _EMO[name] is None: print("warning: no emoji glyph for", repr(name), "- using bulb")
    return _EMO[name] or ICONS["bulb"]


# ------------------------------------------------------------------ timing helpers
def _cue_word(value):
    word = str(value).casefold()
    while word and unicodedata.category(word[0]).startswith("P"):
        word = word[1:]
    while word and unicodedata.category(word[-1]).startswith("P"):
        word = word[:-1]
    return word


def wt(i, prefix, nth=0, end=False):
    if not prefix:
        return LN[i]["end"] if end else LN[i]["start"] + 0.1
    pre = _cue_word(prefix)
    ws = [w for w in LN[i]["words"] if _cue_word(w[0]).startswith(pre)]
    if len(ws) <= nth:
        return LN[i]["end"] if end else LN[i]["start"] + 0.1
    return ws[nth][2] if end else ws[nth][1]


def fit(c, s, x, y, size, color, maxw, tf=FONT_XB, align="c", a=1.0):
    f = skia.Font(tf, size)
    while f.measureText(s) > maxw and size > 14:
        size -= 1; f = skia.Font(tf, size)
    return text(c, s, x, y, size, color, tf, align, a)


# ------------------------------------------------------------------ characters + lip-sync
CAST = EP.get("cast", ["DAD", "TEEN"])
XPOS = [540] if len(CAST) == 1 else [296, 784]
CH = {n: Char(n, x, 2.0 * k) for k, (n, x) in enumerate(zip(CAST, XPOS))}
ORDER = [CH[n] for n in CAST]
random.seed(5)
for c in ORDER:
    t = random.uniform(0.6, 1.5)
    while t < DUR:
        c.blinks.append(t); t += random.uniform(2.0, 4.0)
VIS = {}
for chars, ov in [("aɑ", (0.95, 1.0)), ("æ", (0.85, 1.05)), ("ʌɐ", (0.65, 0.92)), ("ɛe", (0.6, 1.05)),
                  ("ɪi", (0.4, 1.12)), ("ə", (0.42, 0.9)), ("ɚɝ", (0.42, 0.75)), ("oɔ", (0.72, 0.6)),
                  ("uʊ", (0.36, 0.5)), ("w", (0.24, 0.45)), ("ɹr", (0.36, 0.72)), ("l", (0.38, 0.95)),
                  ("mbp", (0.0, 0.85)), ("fv", (0.12, 0.98)), ("θð", (0.26, 0.98)), ("ʃʒ", (0.32, 0.62)),
                  ("sztdnkgŋhjɡɾʔç", (0.26, 0.97))]:
    for ch in chars: VIS[ch] = ov
for c in ORDER:
    c.mo.add(0, 0); c.mw.add(0, 1)
for ln in LN:
    c = CH[ln["speaker"]]
    c.mo.add(ln["start"] - 0.1, 0); c.mw.add(ln["start"] - 0.1, 1)
    for ch, a, b in ln["phonemes"]:
        if ch in VIS:
            o, w = VIS[ch]
            if ch in "mbp":
                c.mo.add(a + 0.01, 0); c.mo.add(b - 0.01, 0); c.mw.add((a + b) / 2, w)
            else:
                c.mo.add((a + b) / 2, o); c.mw.add((a + b) / 2, w)
        elif ch in " ,.!?;:" and b - a > 0.11:
            c.mo.add(a + 0.04, 0.04); c.mo.add(b - 0.03, 0.04)
    c.mo.add(ln["end"] + 0.08, 0); c.mw.add(ln["end"] + 0.08, 1)


# ------------------------------------------------------------------ board scenes -> elements
ELEMS = []  # (t_in, t_out, fn, anchor, pivot)


def el(t_in, t_out, fn, anchor=None, pivot=None):
    ELEMS.append((t_in, t_out, fn, anchor, pivot))


# ------------------------------------------------------------------ big, phone-readable scenes (The CurioKids Club)
# Everything is sized for a phone screen: text 52-96 px, pictures 2-4x bigger, at most a few words per item.
Y0 = BY + 70
scene_starts = [i for i, l in enumerate(ELINES) if l.get("board")]
CUES = []  # (time, line) of every cued item: drives pointing, looks and camera
NAVY = "#1F2D44"
last = len(LN) - 1
_cta_w = [w for w in LN[last]["words"] if w[0].lower().startswith(("subscrib", "follow"))]
T_FOLLOW = _cta_w[0][1] if _cta_w else None


def scene_window(k):
    i = scene_starts[k]
    t0 = LN[i]["start"] - 0.1 if i else 0.05
    t1 = (LN[scene_starts[k + 1]]["start"] - 0.1) if k + 1 < len(scene_starts) else DUR + 1
    if T_FOLLOW: t1 = min(t1, T_FOLLOW - 0.05)  # the panel clears for the Subscribe card
    return i, t0, t1


def cue_t(i, item, default):
    # Animated multi-line scenes can cue a stage from a later dialogue line.
    cue_line = item.get("cue_line", i)
    if item.get("cue") and isinstance(cue_line, int) and 0 <= cue_line < len(LN):
        t = wt(cue_line, item["cue"])
        CUES.append((t, cue_line))
        return t
    return default


def big_text(c, s, x, y, size, color, maxw, tf=FONT_XB, min_size=46, lines=2, outline=None):
    """Fit text in maxw: shrink a little, then wrap to 2 lines, then shrink more. Centred on (x, y)."""
    words = s.split()
    for sz in range(size, min_size - 1, -2):
        f = skia.Font(tf, sz)
        if f.measureText(s) <= maxw:
            rows = [s]; break
        if lines >= 2 and len(words) > 1 and sz <= size * 0.9:
            best = min(range(1, len(words)), key=lambda k: max(f.measureText(" ".join(words[:k])), f.measureText(" ".join(words[k:]))))
            rows = [" ".join(words[:best]), " ".join(words[best:])]
            if max(f.measureText(r) for r in rows) <= maxw: break
    else:  # still too wide at min_size: keep shrinking (one line) until it fits - text must never leave the board
        sz = min_size; f = skia.Font(tf, sz); rows = [s]
        if lines >= 2 and len(words) > 1:
            best = min(range(1, len(words)), key=lambda k: max(f.measureText(" ".join(words[:k])), f.measureText(" ".join(words[k:]))))
            rows = [" ".join(words[:best]), " ".join(words[best:])]
        while max(f.measureText(r) for r in rows) > maxw and sz > 18:
            sz -= 2; f = skia.Font(tf, sz)
    lh = sz * 1.08; y0 = y - lh * (len(rows) - 1) / 2
    for r_ in rows:
        if outline:
            p = skia.Paint(AntiAlias=True, Color=K.hexc(outline)); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(sz * 0.16)
            p.setStrokeJoin(skia.Paint.kRound_Join)
            w_ = f.measureText(r_); c.drawString(r_, x - w_ / 2, y0 + sz * 0.36, f, p)
        text(c, r_, x, y0, sz, color, tf)
        y0 += lh


def pill(c, x, y, label, col, size=46, maxw=None):
    col = THEME.pill_colour(col)
    """Rounded label pill; shrinks the font so it never touches the screen edges."""
    maxw = maxw or (BW - 80)
    f = skia.Font(FONT_XB, size)
    while size > 26 and f.measureText(label) + 56 > maxw:
        size -= 2; f = skia.Font(FONT_XB, size)
    w = min(maxw, f.measureText(label) + 56)
    r = rr(x - w / 2, y - size * 0.8, w, size * 1.6, size * 0.8); shadow_rrect(c, r, 6, 4, 0.2); c.drawRRect(r, P(col))
    text(c, label, x, y, size, "#FFFFFF")


def card_bg(c, x, y, w, h, col, border="#1F2D44"):
    col = THEME.tint(col)
    """Modern UI card (owner: 'modern UI feel'): soft two-layer shadow, gentle top-light gradient, hairline border."""
    r = rr(x - w / 2, y - h / 2, w, h, 28)
    shadow_rrect(c, r, 14, 10, 0.10); shadow_rrect(c, r, 3, 2, 0.10)
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeLinear([(0, y - h / 2), (0, y + h / 2)], [K.hexc(_mixc(col, "#FFFFFF", 0.35)), K.hexc(col)]))
    c.drawRRect(r, g)
    c.drawRRect(r, P(_mixc(col, "#1F2D44", 0.22), 2.5))


def _mixc(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#")
    return "#" + "".join(f"{int(int(a[i:i+2], 16) * (1 - t) + int(b[i:i+2], 16) * t):02X}" for i in (0, 2, 4))


TINTS = ("#FFF1B8", "#DCEBFF", "#FFE0EC", "#DDF7E8", "#EFE3FF", "#FFE6D5")
COLS = ("#FF4D6D", "#0A84FF", "#8E44AD", "#2E9E5B", "#FF8C42")


def build_title(i, t0, t1, sc):
    L, R = sc.get("left", {}), sc.get("right", {})
    lc, rc = (THEME.ACCENT, THEME.INK) if THEME.STUDIO else ("#0A84FF", "#E91E63")
    for side, S, col in ((-1, L, lc), (1, R, rc)):
        x = BCX + side * BW * 0.27
        def f(c, t, e, S=S, x=x, col=col, side=side):
            sl = 1 - smooth((t - t0) / 0.45); xx = x + side * sl * 300
            card_bg(c, xx, BCY - 40, BW * 0.44, 450, TINTS[0 if side < 0 else 2])
            (ico(S.get("icon")) or IX.icon_bulb)(c, xx, BCY - 120, 3.4)
            big_text(c, S.get("label", ""), xx, BCY + 100, 60, col if THEME.STUDIO else S.get("color", col), BW * 0.4)
        el(t0, t1, f, None, (x, BCY))
    mid_fill, mid_line, mid_txt = (THEME.ACCENT, "#FFFFFF", "#FFFFFF") if THEME.STUDIO else ("#FFC93C", NAVY, NAVY)
    el(t0 + 0.4, t1, lambda c, t, e: (c.drawCircle(BCX, BCY - 40, 74, P(mid_fill)), c.drawCircle(BCX, BCY - 40, 74, P(mid_line, 6)),
                                      text(c, sc.get("mid", "?"), BCX, BCY - 40, 78 if len(sc.get("mid", "?")) < 3 else 48, mid_txt)), (BCX, BCY - 40))
    if sc.get("subtitle"):
        el(t0 + 0.9, t1, lambda c, t, e: big_text(c, sc["subtitle"], BCX, BY + BH - 75, 52, NAVY, BW - 60, lines=1), pivot=(BCX, BY + BH - 75))


def build_big(i, t0, t1, sc):
    ic = ico(sc.get("icon", "bulb")) or IX.icon_bulb
    tin = cue_t(i, sc, t0 + 0.15)
    has_sub = bool(sc.get("sub"))
    el(tin, t1, lambda c, t, e: (ic(c, BCX, BCY - (140 if has_sub else 110) + math.sin(t * 3) * 6, 4.6),
                                 big_text(c, sc.get("text", ""), BCX, BCY + (80 if has_sub else 150), 90, NAVY, BW - 60)), (BCX + 200, BCY - 200), (BCX, BCY))
    if has_sub:
        ts = max(cue_t(i, {"cue": sc.get("sub_cue")}, tin + 0.8), tin + 0.5) if sc.get("sub_cue") else tin + 0.8  # never before its headline
        el(ts, t1, lambda c, t, e: pill(c, BCX, BY + BH - 55, sc["sub"], sc.get("sub_color", "#0A84FF"), 48), pivot=(BCX, BY + BH - 55))


def build_gallery(i, t0, t1, sc):
    items = sc.get("items", [])[:6]; n = len(items)
    top = BY + 40
    if sc.get("title"):
        el(t0, t1, lambda c, t, e: pill(c, BCX, BY + 72, sc["title"], sc.get("color", "#FF8C42"), 46), (BCX + 200, BY + 72))
        top = BY + 140
    cols = n if n <= 3 else (2 if n == 4 else 3)
    rows = (n + cols - 1) // cols
    cw = (BW - 40) / cols; rh = (BY + BH - 30 - top) / rows
    for k, it in enumerate(items):
        r_, c_ = divmod(k, cols); in_row = min(cols, n - r_ * cols)
        x = BCX + (c_ - (in_row - 1) / 2) * cw; y = top + rh * (r_ + 0.5)
        ti = cue_t(i, it, t0 + 0.3 + k * 0.6)
        big = min(cw, rh) / 120
        def f(c, t, e, it=it, x=x, y=y, k=k, big=big):
            card_bg(c, x, y, cw - 22, rh - 22, TINTS[k % 6])
            (ico(it.get("icon")) or IX.icon_bulb)(c, x, y - rh * 0.14, big)
            big_text(c, it.get("label", ""), x, y + rh * 0.3, 56 if rows == 1 else 46, NAVY, cw - 50, lines=2, min_size=34)
        el(ti, t1, f, (x + cw / 2 - 30, y - rh / 2 + 30), (x, y))


def build_poem(i, t0, t1, sc):
    """Karaoke style: one verse line at a time, big, with its picture; the poem title stays on top."""
    vl = sc.get("lines", [])[:4]
    el(t0, t1, lambda c, t, e: pill(c, BCX, BY + 72, sc.get("title", "Poem"), "#8E44AD", 44), (BCX + 220, BY + 72))
    times = [cue_t(i, it, t0 + 0.3 + k * 1.6) for k, it in enumerate(vl)]
    for k, it in enumerate(vl):
        ti = times[k]; to = times[k + 1] if k + 1 < len(times) else t1
        def f(c, t, e, it=it, k=k):
            ic = ico(it.get("icon")) or ico(sc.get("icon"))
            if ic: ic(c, BCX, BCY - 50 + math.sin(t * 3.2) * 8, 3.6)
            big_text(c, it.get("text", ""), BCX, BCY + 200, 80, COLS[k % 5], BW - 60, outline="#FFFFFF")
        el(ti, to, f, None, (BCX, BCY + 60))


def _rows(i, t0, t1, items, key, title=None, marks=False):
    top = BY + 50
    if title:
        el(t0, t1, lambda c, t, e: pill(c, BCX, BY + 72, title, "#E91E63", 44), (BCX + 220, BY + 72))
        top = BY + 150
    n = max(1, len(items)); gap = min(150, (BY + BH - 30 - top) / n)
    for k, it in enumerate(items):
        y = top + gap * (k + 0.5)
        ti = cue_t(i, it, t0 + 0.3 + k * 0.7)
        def f(c, t, e, it=it, y=y, k=k, ti=ti):
            card_bg(c, BCX, y, BW - 60, gap - 18, TINTS[k % 6], COLS[k % 5])
            ic = ico(it.get("icon"))
            x0 = BX + 66
            if ic: ic(c, x0 + 30, y, min(1.35, (gap - 40) / 60)); x0 += 96
            maxw = BW - (x0 - BX) - (130 if marks else 60)
            f_ = skia.Font(FONT_XB, 56); s = it.get(key, ""); sz = 56
            while f_.measureText(s) > maxw and sz > 36: sz -= 2; f_ = skia.Font(FONT_XB, sz)
            text(c, s, x0, y, sz, NAVY, FONT_XB, "l")
            if marks and appear(t, ti + 0.3):
                (icon_check if it.get("ok", True) else IX.icon_x)(c, BX + BW - 90, y, 1.6)
        el(ti, t1, f, (BX + BW - 60, y - 30), (BCX, y))


def build_steps(i, t0, t1, sc): _rows(i, t0, t1, sc.get("items", []), "label", sc.get("title"))
def build_checklist(i, t0, t1, sc): _rows(i, t0, t1, sc.get("items", []), "text", sc.get("title"), marks=True)
def build_summary(i, t0, t1, sc): _rows(i, t0, t1, sc.get("rows", []), "text")


def build_compare(i, t0, t1, sc):
    for side, dc in ((-1, "#0A84FF"), (1, "#E91E63")):
        S = sc.get("left" if side < 0 else "right", {}); X = BCX + side * BW * 0.255
        el(t0, t1, lambda c, t, e, S=S, X=X, dc=dc: pill(c, X, BY + 72, S.get("label", ""), S.get("color", dc), 46, BW * 0.46), pivot=(X, BY + 72))
        items = S.get("items", []); n = max(1, len(items)); gap = min(170, (BY + BH - 180) / n)
        for k, it in enumerate(items):
            y = BY + 150 + gap * (k + 0.5)
            ti = cue_t(i, it, t0 + 0.3 + k * 0.6)
            def f(c, t, e, it=it, X=X, y=y, k=k):
                card_bg(c, X, y, BW * 0.48, gap - 18, it.get("bg", TINTS[(k + (0 if X < BCX else 2)) % 6]))
                ic = ico(it.get("icon"))
                if ic: ic(c, X - BW * 0.17, y, min(1.4, (gap - 30) / 60))
                big_text(c, it.get("text", ""), X + (40 if ic else 0), y, 48, NAVY, BW * (0.33 if ic else 0.43), lines=2, min_size=32)
                if it.get("tick") is not None:
                    (icon_check if it["tick"] else IX.icon_x)(c, X + BW * 0.21, y - gap / 2 + 26, 1.0)
            el(ti, t1, f, (X + 220, y - 30), (X, y))
    el(t0, t1, lambda c, t, e: c.drawLine(BCX, BY + 130, BCX, BY + BH - 30, P(NAVY, 3, a=0.15)), pivot=(BCX, BCY))


def build_chat(i, t0, t1, sc):
    """Modern chat UI: user bubbles on the right (blue, white text), AI on the left (white, robot avatar, a short
    'typing' animation before the reply). Bubbles hug their text; avatars stay inside the screen."""
    IN = 52  # inner margin: clears the thickest board bezel
    top = BY + 40
    if sc.get("title"):
        el(t0, t1, lambda c, t, e: pill(c, BCX, BY + 62, sc["title"], sc.get("color", "#0A84FF"), 38), (BCX + 200, BY + 62))
        top = BY + 120
    items = sc.get("items", [])[:3]; n = max(1, len(items)); gap = min(190, (BY + BH - 30 - top) / n)
    top = top + max(0.0, (BY + BH - 30 - top) - gap * n) / 2  # centre the conversation on the screen
    f = skia.Font(FONT_B, 52); maxw = BW - 2 * IN - 150
    def wrap(txt):
        if f.measureText(txt) <= maxw: return [txt]
        w_ = txt.split(); k = min(range(1, len(w_)), key=lambda j: max(f.measureText(" ".join(w_[:j])), f.measureText(" ".join(w_[j:])))) if len(w_) > 1 else 1
        return [" ".join(w_[:k]), " ".join(w_[k:])]
    for k, it in enumerate(items):
        y = top + gap * (k + 0.5); user = it.get("who", "user") == "user"
        ti = cue_t(i, it, t0 + 0.3 + k * 0.8)
        def bubble(c, t, e, it=it, y=y, user=user, ti=ti):
            rows = wrap(it.get("text", "")); tw = max(f.measureText(r_) for r_ in rows)
            bw, bh = tw + 70, 38 + 62 * len(rows); av = 36
            if user:
                x1 = BX + BW - IN; x0 = x1 - bw; ax = None
                fill, tc = "#0A84FF", "#FFFFFF"
            else:
                ax = BX + IN + av; x0 = ax + av + 18; x1 = x0 + bw
                fill, tc = "#FFFFFF", "#1F2D44"
            y0 = y - bh / 2
            r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y0 + bh), 30, 30)
            shadow_rrect(c, r, 10, 6, 0.10)
            if user:
                g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([(0, y0), (0, y0 + bh)], [K.hexc("#3B9BFF"), K.hexc("#0A6CFF")])); c.drawRRect(r, g)
                tail = skia.Path(); tail.moveTo(x1 - 26, y0 + bh - 2); tail.quadTo(x1 + 4, y0 + bh + 6, x1 + 10, y0 + bh - 14); tail.lineTo(x1 - 6, y0 + bh - 30); tail.close(); c.drawPath(tail, P("#0A6CFF"))
            else:
                c.drawRRect(r, P(fill)); c.drawRRect(r, P("#DCE3EE", 2.5))
                c.drawCircle(ax, y0 + bh - av, av, P("#1F2D44")); icon_chat(c, ax, y0 + bh - av, 0.62)
            typing = (not user) and t < ti + 0.55
            if typing:  # three bouncing dots
                for d in range(3):
                    yy = y + math.sin((t - ti) * 9 - d * 0.9) * 6
                    c.drawCircle(x0 + 34 + d * 26, yy, 8, P("#9AA7B8"))
            else:
                yy = y - 31 * (len(rows) - 1)
                for r_ in rows:
                    tx = x0 + 35
                    c.drawString(r_, tx, yy + 52 * 0.36, f, P(tc)); yy += 62
        el(ti, t1, bubble, None, (BX + BW - IN if user else BX + IN, y))


def build_permission(i, t0, t1, sc):
    """'Agent wants to...' permission card with big rows and Allow / Deny buttons."""
    el(t0, t1, lambda c, t, e: (card_bg(c, BCX, BCY, BW - 60, BH - 40, "#FFFFFF", "#0A84FF"),
                                icon_lock(c, BX + 90, BY + 70, 1.0),
                                big_text(c, sc.get("title", "Agent wants to:"), BCX + 30, BY + 72, 48, NAVY, BW - 220, lines=1)), None, (BCX, BCY))
    items = sc.get("items", [])[:3]
    for k, it in enumerate(items):
        y = BY + 170 + k * 105
        ti = cue_t(i, it, t0 + 0.4 + k * 0.6)
        def f(c, t, e, it=it, y=y):
            card_bg(c, BCX, y, BW - 140, 88, "#FFF1B8")
            ic = ico(it.get("icon"))
            if ic: ic(c, BX + 120, y, 1.0)
            big_text(c, it.get("text", ""), BCX + 40, y, 44, NAVY, BW - 280, lines=1, min_size=30)
        el(ti, t1, f, None, (BCX, y))
    ta = cue_t(i, {"cue": sc.get("allow_cue")}, t0 + 1.5)
    def allow(c, t, e):
        y = BY + BH - 80; on = smooth((t - ta - 0.1) / 0.3)
        for k, (lab, col) in enumerate((("DENY", "#B0BEC5"), ("ALLOW", "#2ECC71"))):
            x = BCX - 170 + k * 340
            c.drawRRect(rr(x - 150, y - 44, 300, 88, 44), P(col, a=(0.35 + 0.65 * on) if lab == "ALLOW" else 0.6))
            text(c, lab, x, y, 44, NAVY if lab == "DENY" else "#FFFFFF")
    el(t0 + 0.3, t1, allow, None, (BCX, BY + BH - 80))


BUILD = {"chat": build_chat, "permission": build_permission, "gallery": build_gallery, "poem": build_poem, "title": build_title, "steps": build_steps, "compare": build_compare,
         "checklist": build_checklist, "big": build_big, "summary": build_summary}
import types, diagrams
_E = types.SimpleNamespace(el=el, cue_t=cue_t, ico=ico, big_text=big_text, pill=pill, BX=BX, BY=BY, BW=BW, BH=BH,
                           BCX=BCX, BCY=BCY, LN=LN, K=K)
for _name, _fn in diagrams.BUILDERS.items():
    BUILD[_name] = (lambda f: (lambda i, t0, t1, sc: f(_E, i, t0, t1, sc)))(_fn)
import scenes  # animated explanation scenes (lifecycle, flow, transform, water_cycle, plant_growth)
for _name, _fn in scenes.BUILDERS.items():
    BUILD[_name] = (lambda f: (lambda i, t0, t1, sc: f(_E, i, t0, t1, sc)))(_fn)
scenes.use_for_lists(BUILD, _E)  # lighter list boards: tiles (LIST_STYLE=classic = old rows)
import rattle_scene
BUILD["rattle"] = lambda i, t0, t1, sc: rattle_scene.build(_E, i, t0, t1, sc)
import stock  # real photos / NASA clips (roadmap R1); falls back to a big icon board
import storyboard_runtime  # opt-in persistent storyboard sidecar adapter
_E.BUILD_BIG = build_big
for _n, _fn in stock.BUILDERS.items():
    BUILD[_n] = (lambda f: (lambda i, t0, t1, sc: f(_E, i, t0, t1, sc)))(_fn)
_SCENE_EL = []  # (first element index, end index, scene end) per scene
_STORYBOARD = None
try:
    import storyboard_runtime
    _STORYBOARD = storyboard_runtime.load_for_episode(EP)
    if _STORYBOARD:
        print("storyboard sidecar:", _STORYBOARD.get("storyboard_id"))
except Exception as _storyboard_error:
    raise RuntimeError("storyboard sidecar could not be loaded/validated: " + str(_storyboard_error))

_STORYBOARD_RENDERED = False
_BOARD_EXPLANATION_ACTIVE = storyboard_runtime.board_owns_teaching_area(_STORYBOARD, ELINES)
for k in range(len(scene_starts)):
    i, t0, t1 = scene_window(k)
    sc = ELINES[i]["board"]
    _a = len(ELEMS)
    if _STORYBOARD:
        if not _STORYBOARD_RENDERED:
            storyboard_runtime.build(_E, _STORYBOARD, LN, t0, DUR + 1, wt, el, BX, BY, BW, BH, skia)
            _STORYBOARD_RENDERED = True
        # Preserve the authored opening title scene; the persistent sidecar starts at its first cue.
        if sc.get("type") == "title":
            BUILD.get(sc["type"], build_big)(i, t0, t1, sc)
        # Later board declarations belong to the same persistent sidecar; do not restart it.
    else:
        BUILD.get(sc["type"], build_big)(i, t0, t1, sc)
    _SCENE_EL.append((_a, len(ELEMS), t1))
# No empty board while the next picture waits for its cue word (owner, 2026-11-23, as on kids): a board stays until the
# next board's first element appears, then they cross-fade. BOARD_BRIDGE=off = old behaviour.
if os.environ.get("BOARD_BRIDGE", "on").strip().lower() not in ("off", "0", "no", "false"):
    for k in range(len(_SCENE_EL) - 1):
        a, b, t1 = _SCENE_EL[k]; na, nb, _ = _SCENE_EL[k + 1]
        if nb <= na: continue
        first_in = min(ELEMS[j][0] for j in range(na, nb))
        if first_in <= t1 + 0.1: continue
        for j in range(a, b):
            ti, to, fn, an, pv = ELEMS[j]
            if to is not None and abs(to - t1) < 0.01:
                ELEMS[j] = (ti, first_in + 0.12, fn, an, pv)

import cta
KIDS_CTA = False
if T_FOLLOW:
    for k_ in range(3):  # tap sounds (the card itself is drawn on the top layer)
        el(T_FOLLOW + 0.9 + k_ * 1.0, T_FOLLOW + 1.0 + k_ * 1.0, lambda c, t, e: None)
LOOP = EP.get("loop_card")
if LOOP:
    tl = wt(last, LOOP.get("cue", "next"))
    def loopcard(c, t, e):  # top part of the panel; the Subscribe card sits underneath
        (ico(LOOP.get("left")) or IX.icon_bulb)(c, BCX - 260, BY + 170, 2.8); (ico(LOOP.get("right")) or IX.icon_bulb)(c, BCX + 260, BY + 170, 2.8)
        c.drawCircle(BCX, BY + 170, 62, P("#FFC93C")); c.drawCircle(BCX, BY + 170, 62, P(NAVY, 6)); text(c, "?", BCX, BY + 170, 76, NAVY)
        big_text(c, LOOP["text"], BCX, BY + 330, 72, NAVY, BW - 60, lines=2)
    el(tl, DUR + 1, loopcard, (BCX + 300, BY + 150), (BCX, BY + 260))


def draw_board(c, t):
    swing = max(0.0, 1.0 - t / 0.45) if not getattr(bg_line, "KIDS", False) else 0.0
    if swing > 0:  # 3D entrance: the display swings in on its left hinge (~0.45 s), then stays flat (readable)
        e = swing * swing * (3 - 2 * swing); ang = 55 * e
        c.save(); c.translate(BX, BCY); c.skew(0, -0.18 * e); c.scale(max(0.05, math.cos(math.radians(ang))), 1.0 - 0.06 * e)
        c.translate(-BX, -BCY)
    K.draw_board_frame(c, t)
    for n_, (t_in, t_out, fn, anchor, pivot) in enumerate(ELEMS):
        e = appear(t, t_in, t_out)
        if not e: continue
        px, py = pivot or anchor or (BCX, BCY)
        scaled(c, px, py, e); fn(c, t, e); c.restore()  # pop-in
    c.restore()
    bg_line.draw_board_front(c, t)  # curtains etc. in FRONT of the content
    if swing > 0: c.restore()


# ------------------------------------------------------------------ automatic acting
PARTNER = {n: (20 if c.x < 500 else -20 if c.x > 580 else 0) for n, c in CH.items()}
BOARD = {n: ((12, -12) if c.x < 500 else (-12, -12) if c.x > 580 else (0, -16)) for n, c in CH.items()}
cues_by_line = {}
for tc, i in sorted(CUES):
    cues_by_line.setdefault(i, []).append(tc)
for i, ln in enumerate(LN):
    sp = CH[ln["speaker"]]; others = [n for n in CAST if n != ln["speaker"]]
    lsn = others[0] if others else None; li = CH[lsn] if lsn else None
    a, b = ln["start"], ln["end"]; dur = b - a; txt = ln["text"].strip()
    sp.look(a - 0.25, 0, 0)
    if li: li.look(a - 0.1, PARTNER[lsn], 0, 3)
    q, ex = txt.endswith("?"), "!" in txt
    if q:
        sp.gesture(1, "palms", a + 0.1, min(b, a + 2.4)); sp.gesture(-1, "palms", a + 0.15, min(b, a + 2.45))
        sp.brows(a, 0.9, 0.5); sp.smile.add(a, 0.25)
    elif ex and dur < 3.5:
        sp.gesture(sp.inner, "fist", a + 0.05, a + 0.9); sp.brows(a, 0.8, 0.3); sp.smile.add(a, 0.85)
    else:
        sp.gesture(-sp.inner, "explain", a + 0.1, min(b, a + 2.6)); sp.brows(a, 0.35, 0.2); sp.smile.add(a, 0.6)
    for k, tc in enumerate(cues_by_line.get(i, [])):
        if k == 0 or tc - cues_by_line[i][k - 1] > 1.2:
            sp.gesture(sp.inner, "point" if k % 2 == 0 else "point2", tc - 0.12, min(b, tc + 1.2))
            sp.look(tc - 0.15, *BOARD[ln["speaker"]]); sp.look(min(b, tc + 1.1), 0, 0)
            if li: li.look(tc + 0.05, *BOARD[lsn]); li.look(tc + 1.3, PARTNER[lsn], 0, 3)
    if li and dur > 5 and lsn == CAST[0]:
        li.gesture(li.inner, "chin", a + 0.6, a + min(dur - 0.6, 3.5))
    sp.brows(b + 0.4, 0, 0)
    if li: li.nod(b - 0.1, 8)
    for c in ([sp, li] if li else [sp]):
        c.smile.add(b + 0.5, 0.45)

# finale: hop + wave + happy eyes
lastl = LN[last]
CH[lastl["speaker"]].hop.add(lastl["start"], 0)
for dt, v in ((0.12, 40), (0.3, 0), (0.36, -6), (0.44, 0)):
    CH[lastl["speaker"]].hop.add(lastl["start"] + dt, v)
if T_FOLLOW:
    tw_end = min(DUR - 0.2, (wt(last, LOOP.get("cue", "next")) - 0.2) if LOOP else DUR - 0.2)
    for c in ORDER:
        s = -c.inner
        c.pose(s, "rest", T_FOLLOW - 0.3); k = 0
        while T_FOLLOW + k * 0.27 < tw_end:
            c.arm[s][0].add(T_FOLLOW + k * 0.27, 128 + (8 if k % 2 else -4)); c.arm[s][1].add(T_FOLLOW + k * 0.27, 168 + (22 if k % 2 else -18)); k += 1
        c.hand[s].append((T_FOLLOW - 0.1, "open")); c.hand[s].sort(); c.pose(s, "rest", tw_end + 0.3)
        c.smile.add(T_FOLLOW, 0.92); c.brows(T_FOLLOW, 0.8, 0.3)

# ------------------------------------------------------------------ drone, camera, punches
bit_keys = [(0, (540, 60)), (0.6, (960, 860))]; idle = [(980, 860), (100, 860)]; lastt = 0.6
for (t_in, t_out, fn, anchor, pivot) in sorted(ELEMS, key=lambda e: e[0]):
    if anchor and t_in - lastt > 0.5:
        bit_keys.append((t_in + 0.2, (min(1000, anchor[0] + 40), max(200, anchor[1] - 40)))); lastt = t_in
for i in range(len(LN)):
    bit_keys.append((LN[i]["end"] + 0.2, idle[i % 2]))
for tt, (x, y) in sorted(bit_keys):
    K.BITX.add(tt, x); K.BITY.add(tt, y)

SHOTS = [(0.0, "wide")]
for i, ln in enumerate(LN):
    if i == 0:
        continue
    who = ln["speaker"] if len(CAST) > 1 else ("wide" if i % 3 else ln["speaker"])
    _sc_i = max([j for j in scene_starts if j <= i] or [0])
    if ELINES[_sc_i].get("board", {}).get("type") in list(diagrams.BUILDERS) + list(scenes.BUILDERS) + ["photo", "clip", "rattle"]:  # keep the animated diagram on screen
        who = "board"
    SHOTS.append((ln["start"] - 0.05, "wide" if i % 4 == 0 or i == last else who))
    cl = cues_by_line.get(i, [])
    if cl and ln["end"] - ln["start"] > 2.5:
        SHOTS.append((cl[0] - 0.1, "board"))
        if ln["end"] - cl[0] > 4.5:
            SHOTS.append((cl[0] + 3.0, "wide"))
if T_FOLLOW:
    SHOTS.append((T_FOLLOW - 0.1, "wide"))
if LOOP:
    SHOTS.append((wt(last, LOOP.get("cue", "next")) - 0.1, "board"))
SHOTS.sort()
dedup = []
for t_, k in SHOTS:  # drop cuts closer than 1.2 s and repeated shots
    if dedup and (t_ - dedup[-1][0] < 1.2 or k == dedup[-1][1]):
        if t_ - dedup[-1][0] < 1.2 and len(dedup) > 1:
            dedup[-1] = (dedup[-1][0], k)
        continue
    dedup.append((t_, k))
SHOTS = dedup
if THEME.OPEN:  # frameless look: no speaker close-ups (they push the board half out of frame and cut its text)
    _o = []
    for t_, k in SHOTS:
        k = k if k in ("wide", "board") else "wide"
        if not _o or _o[-1][1] != k: _o.append((t_, k))
    SHOTS = _o
HEADY = {"DAD": (1090, 1.95), "TEEN": (1150, 1.95), "MIA": (1150, 1.95), "LEO": (1320, 2.2)}
CAMS = {"wide": (540, 960, 1.0, 1.05), "board": (540, 930, 1.03, 1.05)}
for n, c in CH.items():
    hy, z = HEADY[n]
    CAMS[n] = (c.x + (10 if c.x < 540 else -10 if c.x > 540 else 0), hy, z, z + 0.1)
if os.environ.get("CAM_STYLE", "steady").strip().lower() == "steady" and os.environ.get("FORMAT") != "long":
    # owner, 2026-11-23 (same as kids): no cut-in close-ups or slides toward the speaker. One fixed, full frame;
    # the speaker gets a golden floor spotlight + small step forward (kit2d.speaker_glow / speaking).
    for k_ in list(CAMS): CAMS[k_] = (540, 960, 1.0, 1.0)  # AInation's characters stand close under the board: keep the full frame
    K.STEADY = True
PUNCH = [wt(i, l["punch"]) for i, l in enumerate(ELINES) if l.get("punch")]

# AInation CTA is reserved for the final spoken CTA/outro. Do not place a
# mid-roll Subscribe pill over the technical explanation or its board.
_top1 = K.draw_top
K.draw_top = lambda c, t: (_top1(c, t), cta.end_card(c, t, T_FOLLOW, K, KIDS_CTA, cy=BY + BH - 110) if T_FOLLOW and not _BOARD_EXPLANATION_ACTIVE else None)
def _speaker_x(t):
    cur = LN[0]
    for ln in LN:
        if ln["start"] - 0.2 <= t: cur = ln
    return CH[cur["speaker"]].x
bg_line.SPEAKER_X = _speaker_x
K.CHARS = ORDER; K.SHOTS = SHOTS; K.CAMS = CAMS; K.PUNCH = PUNCH; K.LOGO_T = T_FOLLOW or DUR + 10
K.SAFE_W = BW - 24  # board inner width: text never runs past the board edges
K.draw_board = draw_board; K.CHARMOD = char_line; K.draw_bg = bg_line.draw_bg; K.draw_board_frame = bg_line.draw_board_frame


def worker(args):
    out, fs = args
    for f in fs:
        K.render_frame(f).save(os.path.join(out, f"f{f + 1:04d}.png"), skia.kPNG)
    return len(fs)


def make_thumbnail():
    import thumbnail
    path = thumbnail.make(os.path.join(B, "thumbnail.jpg"), K, ORDER, EP, ico)
    print("thumbnail", path)


if __name__ == "__main__":
    if os.environ.get("THUMB_ONLY"):
        make_thumbnail(); sys.exit(0)
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    frames = [int(x) for x in sys.argv[2:]] or list(range(NF))
    n = int(os.environ.get("WORKERS", os.cpu_count() or 2))
    try:  # every board icon downloaded ONCE here; workers never download -> the same picture in every frame (no flicker)
        print("3D icons ready:", icons3d.prefetch([ELINES, EP.get("loop_card"), EP.get("cast")]))
    except Exception as e:
        print("note: icon prefetch skipped:", str(e)[:100])
    os.environ["ICONS3D_NO_DOWNLOAD"] = "1"
    with Pool(n) as pool:
        print("rendered", sum(pool.map(worker, [(out, frames[j::n]) for j in range(n)])))
    pops = sorted(set(round(e[0], 3) for e in ELEMS if e[0] > 0.3))
    try:
        make_thumbnail()
    except Exception as e:  # a thumbnail problem must never block the video
        print("thumbnail failed:", e)
    json.dump({"frames": NF, "pops": pops, "shots": [(t_, k) for t_, k in SHOTS]}, open(os.path.join(B, "shots.json"), "w"))
