# Project Progress

**Last updated:** 2026-12-09T19:30:00+05:30
**Current phase:** Repository audit and unified AInation professional-content/visual-engine roadmap.
**Overall status:** Production automation and content libraries exist on `main`. The visual-engine integration is on `feature/visual-storytelling-engine` / PR #35; CI passed 3/3 at audited head, but user has not approved rendered output. Kinetic caption styling is design-only and has now been preserved on the unified branch. Professional channel strategy is confirmed but not yet fully reflected in config/playbook or existing content.

## Current verified snapshot (2026-12-09)
- Audited `main` at `0709a69b213b52f8d2c6f073184e9997e97979ab`; recursive tree was complete (not truncated).
- Main contains daily Shorts and weekly long-form workflows, art/radar/analytics workflows, production modules, 48 numbered Shorts, 8 long-form episodes and 20 AI-concept scripts.
- Main includes SRT caption-track generation/upload in `pipeline/subtitles.py`; it does **not** include the requested expressive on-screen kinetic caption renderer.
- Current scene planner is deterministic/rule-based. It is not a general storyboard/semantic layout engine.
- PR #35 contains consolidated RAG architecture + tokenization prototypes; its 3 CI workflows passed at head `8d2cc753da8a2fbfd0f8d877611de2931d5d4f7b`. No MP4 has been inspected/approved; do not merge.
- PR #25 transcript styling was documentation-only. Its design has been copied to `docs/TRANSCRIPT_STYLING_PLAN.md` on the unified branch.
- User confirmed: professional technology audience; hybrid Shorts + detailed technical videos.
- Branch/PR inventory and ahead/behind comparisons are in `docs/REPOSITORY_AUDIT_AND_PENDING_TASKS_2026-12-09.md`.

## Current top priorities
1. Update channel config and create a professional AInation editorial playbook/content-depth rubric.
2. Implement persistent storyboard state, fixed layout/topology and progressive drawing; make RAG the first visual acceptance case.
3. Implement kinetic on-screen caption styling as a separate synchronized overlay layer.
4. Render and inspect RAG + tokenization MP4s before PR #35 can merge.
5. Reconcile growth/analytics PR #11 with roadmap PR #10; independently review weekly art PR #23.
6. Audit workflow safety, dry-run behavior, API/privacy/cost and operational reliability.
7. Clean obsolete branches only after unique commits and unmerged work are checked.

## Update protocol
After every meaningful work session, update `PROGRESS.md`, append rationale/outcomes to `CONVERSATION.md`, keep `PLAN.md` aligned with material strategic changes, and refresh `AGENT_HANDOVER.md` so another agent can resume without chat history. Never mark a task complete without repository evidence or an inspected output.

---


## Current snapshot (verified 2026-11-10)
- `pipeline/daily.py`, upload/render/QC modules, episode state, and daily/weekly GitHub Actions workflows are present on `main`.
- `pipeline/analytics.py`, `tests/test_analytics.py`, `docs/ANALYTICS.md`, and `.github/workflows/youtube-analytics.yml` are present on `feat/youtube-growth-engine`.
- The analytics workflow is read-only and does not change publishing, upload credentials, or episode state.
- GitHub Actions scheduled workflows only execute from the default branch; the analytics schedule will become active after the feature branch is merged. A manual workflow run can be selected from the branch once GitHub exposes the workflow there.
- Four analytics unit tests passed in GitHub Actions for both repositories on 2026-11-10, including SQLite persistence and CSV/Markdown export coverage. The live API call was intentionally skipped because `YT_ANALYTICS_REFRESH_TOKEN` is not configured. The first live report remains blocked until that secret is configured with `https://www.googleapis.com/auth/youtube.readonly` and YouTube Analytics API is enabled.

## Completed
- [x] Agreed on three channel themes and sequential launch.
- [x] Agreed to start with Shorts rather than 5–15 minute videos.
- [x] Agreed English narration and global audience.
- [x] Agreed on screen recordings, animation, and AI visuals as presentation modes.
- [x] Agreed to minimize manual work using skills, agents, and workflows.
- [x] Agreed on 5–7 hours/week and ₹0 additional monthly subscription budget.
- [x] Identified three candidate YouTube skill repositories for evaluation.
- [x] Agreed GitHub documents will preserve continuity across ChatGPT conversations.
- [x] Created private repository: https://github.com/ambujkhanna/youtube-studio-automation
- [x] Initialized core project documentation.

## In progress
- [x] Add the AImation Studio starter folder, channel configuration, and Windows development guide.
- [ ] Review candidate skills, licenses, and runtime compatibility.
- [x] Select Windows as the development platform.
- [ ] Confirm Windows version and hardware specifications.

## Current blockers and open decisions
- Create a separate read-only OAuth refresh token for AInation Studio using `https://www.googleapis.com/auth/youtube.readonly`; do not replace the upload token.
- Confirm the YouTube Analytics API is enabled in the Google Cloud project.
- Decide whether the SQLite database should remain an Actions cache/artifact or move to a durable private store. The cache is best-effort; each run's artifact is retained for 90 days.
- The new workflow and unit tests have run successfully on the feature branch. The daily schedule will only activate after the feature branch is merged into the default branch.

## Current next actions
1. Configure `YT_ANALYTICS_REFRESH_TOKEN` in repository Actions secrets using the correct AInation Studio Brand Account.
2. Review and run the analytics unit tests on the feature branch or after merging.
3. Run a manual analytics collection for a completed date range and inspect the CSV, Markdown report and SQLite output.
4. Decide on durable analytics retention before relying on long-term trend comparisons.
5. Use the first verified report to establish channel baselines before making content/thumbnail experiments.


## AI concepts script batch — 2026-11-15T18:54:12.898Z
- [x] Added 20 individual AInation Studio custom-script files under `scripts/ai-concepts-*` covering the 20 concepts from the user's Instagram reference image.
- [x] Each file uses the documented custom-script header and DAD/TEEN dialogue format, with title, cover, hashtags, description, tags, title board and picture cues.
- [ ] Dry-run each script through the Daily AInation Short workflow and review the rendered videos before publishing.
- Note: Topics 18 and 20 were partly obscured in the screenshot and were interpreted as Evaluation and AI Agents respectively.

## Update protocol
At the end of every meaningful work session:
- Append a timestamped entry to CONVERSATION.md with new requirements, decisions, outcomes, and rationale.
- Update this file's Last updated, phase, completed/in-progress items, blockers, and next actions.
- Update PLAN.md or OVERALL_OBJECTIVE.md only if their content materially changes; timestamp each updated file.
- Never mark a task complete until repository state or output has been verified.
- Use ISO 8601 timestamps with timezone, e.g. 2026-10-30T22:20:45+05:30.


## Repository update — 2026-10-30T22:22:27+05:30 (2026-10-30T16:52:27Z)
- [x] Updated README.md with the project overview and links to the core documents.
- [x] Created OVERALL_OBJECTIVE.md, PLAN.md, PROGRESS.md, and CONVERSATION.md.
- [x] Read back all five Markdown files from GitHub to verify that the commits are present.
- [ ] Starter channel folders and production implementation remain pending.


## Documentation depth and portability requirement

The user explicitly requires detailed, self-explanatory Markdown documentation so that a fresh ChatGPT conversation or a different AI agent can understand the project's background, scope, constraints, channel strategy, implementation approach, current status, decisions, future scope, and next actions without access to the original conversation. A dedicated AGENT_HANDOVER.md is being added as the entry point.

## Verified vs unverified implementation

**Verified:** private repository exists; GitHub integration has read/write/admin access; README and four core Markdown files were previously committed and read back successfully.

**Not implemented or tested:** production code; agent runtime; installed/adapted skills; Python/FFmpeg pipeline; local TTS; image/video automation; QC scripts; YouTube OAuth/API; first Short; publishing; analytics integration.

Do not mark these items complete based on plans or discussion alone.

## Next actions (ordered)

1. Complete and read back the detailed documentation and AGENT_HANDOVER.md.
2. Add starter channel directories and configuration templates.
3. Inspect candidate skill repositories, licenses, dependencies, runtimes, external services, and cost limits.
4. Confirm the actual target development machine/OS (earlier context mentions Mac M2 but must not be assumed current).
5. Select the smallest viable local toolchain.
6. Create Channel 1 playbook, backlog, and pilot brief.
7. Produce one Short end-to-end; record time, manual interventions, cost, and defects.

## New agent operating requirement

A new agent must read AGENT_HANDOVER.md, OVERALL_OBJECTIVE.md, PLAN.md, PROGRESS.md, and CONVERSATION.md before making changes. It must verify the live repository, avoid asking for already documented details, follow the exact next action in this file, and update timestamped project records after meaningful work.

## New user request — daily end-to-end video automation

**Recorded:** 2026-10-30T22:28:47.380+05:30 (2026-10-30T16:58:47.380Z)

The user explicitly requested that the project now move from planning into implementation, configure an automated daily workflow, generate a video each day, and publish it to YouTube with an appropriate title, description, and hashtags.

This is a new scope requirement. It supersedes the earlier default of requiring approval for every future upload, but does not remove the need to validate the first end-to-end run, authorize the target YouTube channel, and prevent publishing when factual, rights, or technical checks fail.

### Current capability assessment
- No YouTube publishing connector is currently connected/verified in this conversation.
- Plugin discovery surfaced vidIQ (research/idea/analytics assistance), Metricool (social scheduling and supported publishing actions; YouTube write support must be verified before relying on it), Windsor.ai (analytics/data connectors), and Runway (media generation; may involve a separate paid account/credits).
- No tool has yet been authorized to upload to the user's YouTube channel.
- No daily video-rendering workflow, scheduler, OAuth integration, or media-generation pipeline has been implemented.
- A daily schedule cannot be responsibly configured until its execution time is known and a real publishing path is established.

### Immediate prerequisites
1. User to specify daily publishing/run time in India Standard Time (IST).
2. Verify target YouTube channel and obtain authorization through YouTube OAuth or a verified publishing connector.
3. Confirm execution environment and persistent scheduler.
4. Select a zero-cost media generation/narration/rendering path, with limitations recorded.
5. Build and test the first Short end-to-end; only then enable unattended daily publication.

### Next action
Ask the user for the preferred daily run/publish time in IST. In parallel, continue designing the local-first pipeline and verify the safest available YouTube publishing route. Do not claim automatic publishing is configured until an authorized upload test succeeds.


## New user decision — initial daily publishing time

**Recorded:** 2026-10-30T22:33:57+05:30 (2026-10-30T17:03:57Z)

The user selected **7:00 PM IST daily** as the initial publishing target, with a later adjustment based on audience reach. Metricool is connected and reports one YouTube destination; its scheduling interface supports YouTube Shorts metadata. The destination identity still needs to be matched to AImation Studio.

**Verified:** Metricool connection and YouTube destination availability.

**Not implemented:** video generation, renderer, media delivery, persistent daily scheduler, successful upload, and analytics feedback loop. No video has been generated, uploaded, or scheduled. Do not create a recurring task that only wakes ChatGPT but cannot produce and deliver the media.

**Next actions:** verify the destination identity; create Channel 1 configuration; confirm development environment; implement and validate a pilot Short; then activate the 7:00 PM IST daily schedule.


## Channel 1 naming decision — 2026-10-30T22:36:37+05:30 (2026-10-30T17:06:37Z)

- [x] Working name selected: **AImation Studio**.
- [ ] Check YouTube name/handle availability and relevant trademark conflicts before final brand lock.
- [x] Confirm broad AI/technology positioning: AI tools, agents, automation, practical demos, and technology.


## Development environment decision — 2026-10-30T22:37:39+05:30

The user confirmed Windows as the development platform. Exact Windows version and hardware specifications remain unknown and must be checked before selecting local models or GPU-dependent tools. Next: add the AImation Studio channel configuration and a Windows setup guide, then begin the first production-engine phase.


## Starter configuration created — 2026-10-30T22:37:39+05:30 (2026-10-30T17:07:39Z)

Verified on GitHub: `channels/aimation-studio/README.md`, `channels/aimation-studio/channel.config.json`, and `docs/WINDOWS_DEVELOPMENT.md` have been created. These are setup/configuration artifacts only; no renderer or production code exists yet. The channel config intentionally keeps publishing disabled and initial privacy private until the destination and pilot are validated.


## Channel positioning confirmed — 2026-10-30T22:42:04+05:30 (2026-10-30T17:12:04Z)

The user selected option 1: **Broad AI channel**. AImation Studio will cover AI tools, AI agents, automation, practical demonstrations, and technology. It is not an AI-animation-only channel; animation may be used as a visual style. The machine-readable channel configuration and channel brief have been updated to reflect this decision. Name/handle/trademark checks remain pending.


## Current channel strategy

AImation Studio's broad AI/technology positioning is confirmed: AI tools, AI agents, automation, practical demonstrations, real-world use cases, productivity workflows, experiments, and emerging technology explained clearly. It is not an AI-animation-only channel. Animation may be used as a visual technique.


## 2026-10-31T00:20:51+05:30 (2026-10-30T18:50:51Z) — Animation reference accepted; production engine remains blocked

**User decision:** The uploaded 10-second reference is the quality benchmark for AImation Studio. The user explicitly approved the polished 3D CGI character-animation style. Reference properties measured: 720×1280, 24 FPS, 10 seconds. Sampled frames show a detailed classroom, expressive silver robot, school-age boy, teacher/adult characters, scene changes, and character pose changes.

**Acceptance criteria added:**
- Real continuous character and environment movement; expressive gestures/reactions and facial animation.
- Convincing dialogue, separate natural voices, and synchronized lip movement when characters speak.
- Consistent character appearance across shots and episodes.
- Detailed animated environments, purposeful camera/shot changes, and transitions.
- Final target 1080×1920 vertical Shorts.
- Static storyboards, sprite-sheet crops, slideshow cuts, and motion-graphics-only output do not pass.

**Skills status verified:** The three user-shared repositories were fetched and their README/LICENSE files inspected. All three fetched LICENSE files declare MIT. They are external GitHub repositories, not installed skills in this ChatGPT runtime and are not currently executing in the project. Their roles and setup/cost implications are recorded in CONVERSATION.md. No skill installation or adaptation has been completed.

**Current blocker:** No genuine video-generation or rigged-character/lip-sync renderer is available in this ChatGPT session. The requested new sample video has NOT been generated. Do not substitute a static montage. Evaluate a real Windows-compatible animation pipeline and disclose all costs/rights/API constraints before adoption. Preserve ₹0 additional recurring budget unless the user approves a paid option.

**Next actions:**
1. Evaluate the three shared skill repos in detail for useful reusable creator workflow components; keep content strategy/SEO skills separate from the actual animation renderer.
2. Research real 3D/2D character animation and video-generation options that can deliver the approved quality, including consistency, lip-sync, commercial rights, automation, Windows hardware fit, and price.
3. Verify the user's GPU model/VRAM before recommending local rendering/generation.
4. Build a genuine short pilot only after selecting a feasible engine; require user review before public publishing.
5. Continue timestamped CONVERSATION.md and PROGRESS.md updates after each meaningful prompt/work session.

**Verified not done:** no new sample video, no renderer, no automated daily generation, no upload/scheduling, and no change to publishing enablement.


## 2026-10-31T00:40:00+05:30 (2026-10-30T19:10:00Z) — Skills installer prepared; skill-guided pilot script drafted; video render blocked

**User instruction:** Every user conversation turn, including casual or non-productive messages, must be recorded in CONVERSATION.md with a timestamp. Continue this rule without exception while actively maintaining the repository.

### Added to repository
- `scripts/install-youtube-skills.ps1` — Windows installer for the three user-selected GitHub skill repositories.
- `docs/YOUTUBE_SKILLS.md` — installation and usage guide, API/cost notes, verification checklist, and animation quality gate.
- `samples/aimation-studio-pilot-script.md` — skill-guided 40–44 second Alex/Mia Short script about AI agents vs chatbots, with shot plan, metadata, and quality checklist.

### Skill status
- Source directory listings and core skill instructions have been fetched and reviewed.
- Skill workflows were applied to the sample script/metadata package.
- Installer clones the three repositories under `vendor/youtube-skills/`, copies Claude YouTube into `%USERPROFILE%\.claude\skills\youtube`, and copies the other skill folders into project-local `.codex\skills\`.
- **Not yet installed on user's Windows machine:** PowerShell has not been executed from this chat. The installer and instructions are committed, but installation verification requires the user to run it and confirm the expected files / skill discovery.
- ChatGPT hosted runtime cannot load these external skills as native runtime extensions. It can consult their skill instructions when available. Do not misrepresent this.

### Actual video status
No actual sample video has been rendered. No genuine video-generation / rigged-character / lip-sync engine is available in this chat. The pilot script is not a video. Do not generate a static montage and label it animation. Need a real animation renderer and confirmed local GPU/VRAM or a reviewed cloud option. Preserve ₹0 recurring spend unless user approves a paid service.

### Next actions
1. User runs `scripts/install-youtube-skills.ps1` from Windows project root and shares output or errors.
2. Verify the installed folders and agent discovery; then use the installed creator skills for research, script, hooks, packaging, and QC.
3. Confirm GPU model/VRAM.
4. Evaluate real character-animation/video-generation options with commercial rights, lip-sync, API/batch automation, output quality, and cost.
5. Generate and review an actual moving pilot only after the renderer is available; no public publishing before user approval.


## 2026-10-31T01:05:00+05:30 (2026-10-30T19:35:00Z) — Animation engine research complete; no MP4 render yet

### Recommended first test
Autodesk Flow Studio Free, with Blender as a finishing/lip-sync fallback. Research is documented in `docs/ANIMATION_ENGINE_EVALUATION.md`.

- Flow Studio Free: $0, 300 credits/month, one performer at a time, 720p export with watermark.
- Flow Studio Lite: $10/month or $7/month annual billing, two mocap performers and 1080p export without watermark. Do not subscribe without user approval.
- Critical caveat: automatic lip-sync for arbitrary custom 3D characters in Flow Studio's 3D Editor is not explicitly guaranteed by the docs reviewed. Must be demonstrated in a proof before committing.
- Blender Lip Sync extension provides phoneme-based shape-key animation; iClone/AccuLIPS is a higher-cost dedicated fallback; NVIDIA Audio2Face is unsuitable for the current known 8 GB RAM PC unless hardware is upgraded/confirmed.

### Sample render status
**Not generated.** This ChatGPT session has no Flow Studio connector, browser/computer-use control, or video generation tool; cannot sign into the user's Flow Studio account or export an MP4. No static montage will be passed off as animation.

### Next actions
1. User opens https://app.flowstudio.com and uses the free tier to test two characters and an 8–12 second dialogue exchange.
2. Share the exported proof clip here; inspect movement, facial acting, voices, lip-sync, character consistency and export quality.
3. If the free-tier proof passes, user can explicitly approve Lite for 1080p/two-person mocap.
4. If lip-sync fails, test a Blender shape-key workflow or iClone/AccuLIPS before selecting the production stack.
5. No publishing or scheduling until the user approves the actual pilot.


## 2026-10-30T19:18:39.753Z — First no-credit ChatGPT-rendered animation prototype

Rendered a 10-second vertical 720×1280, 24 fps MP4 directly in the hosted execution environment using procedural Python/Pillow animation and FFmpeg. It contains two original stylized 2D characters (Alex and Mia), continuous body movement, blinking, simple arm gestures, alternating mouth motion, animated background accents, and timed captions. No Hansora/Higgsfield/external video-generation credits or user-side installation were used.

**Status: technical prototype only.** It is not 3D animation, has no generated voice audio, and mouth motion is not phoneme-synchronized lip-sync. User review is pending. Do not treat it as approval of production quality. Next: collect user feedback and improve the free procedural approach only if acceptable; paid generation remains disabled without explicit approval.

## 2026-11-01T14:13:11+05:30 (2026-11-01T08:43:11Z) — Claude Code session: zero-cost 3D animation pipeline (in progress)

### Verified in this session
- [x] Free toolchain runs headless on CPU: Blender 5.2.3 (`bpy`), Kokoro-82M text-to-speech, FFmpeg with libass.
- [x] Exact phoneme timings extracted from the Kokoro model for lip-sync.
- [x] 30-second "AI Agents vs Chatbots" dialogue generated with two distinct natural voices.
- [x] Procedural Blender scene built:
  - rigged stylised characters Alex and Mia with lip-sync, blinks, gaze, brows and gestures;
  - an animated lab set and a hologram panel synced to the spoken words;
  - a drone and multi-camera cuts.
- [x] Test frames reviewed. Cycles with denoising chosen over EEVEE.
- [x] Finishing script written: captions, original music and sound effects, 1080×1920 export.
- [x] Low-resolution full-length preview rendered.

### In progress
- [ ] Final full render (more than 2 hours of CPU time, no GPU).
- [ ] Deliver the MP4 for user review.

### Blockers
- The pipeline code exists only in the Claude Code session. It is not committed yet because the session has no push access.
- The reference Short could not be viewed because youtube.com is blocked in the session.
- CPU render time is about 20 s per frame at 720×1280. Daily automation needs a GPU host, a lower resolution or simpler shading.

### Next actions
1. Finish the final render and send the MP4 for review.
2. User decides whether the stylised look is acceptable, or whether better character assets are needed. Licensed rigged models would drop into the same pipeline.
3. Grant write access so the pipeline code (`tts.py`, `scene.py`, `render.py`, `finish.py`) can be committed.
4. Turn the pipeline into a script-in, MP4-out tool for the daily workflow.


## 2026-11-02T23:16:25+05:30 (2026-11-02T17:46:25Z) — Daily automation built (Claude Code session)

- [x] Episode-as-data format (`episodes/<id>/episode.json`) + generic renderer (`pipeline/episode_engine.py`): automatic acting, 8 board-scene templates, automatic camera.
- [x] First backlog written with the public YouTube skills applied: EP002–EP008 (61–68 s each, 1–2 min target): prompts, hallucinations, how ChatGPT works, AI privacy, deepfakes, AI images, everyday AI.
- [x] `pipeline/daily.py`: validate → render → QC (1080×1920, 45–180 s, audio level, captions, metadata) → upload scheduled 19:00 IST → `episodes/state.json`. Fail-closed.
- [x] GitHub Actions workflow `.github/workflows/daily-short.yml` (daily 14:45 IST + manual run; dry-run option; MP4 kept as artifact 14 days).
- [x] Tested end-to-end here in dry-run (EP003 rendered + QC passed). YouTube upload code not testable from the build session (no API access) — first real run will confirm.
- Fixed: `kit2d.py` no longer requires the legacy `char2d` module; `tts.py` writes timing next to itself (`pipeline/build`).

### Next actions
1. Push this update; run the workflow once with **dry_run** and watch the artifact.
2. Do the one-time YouTube OAuth + GitHub secrets (`docs/AUTOMATION_SETUP.md`).
3. First real run; then apply for the YouTube API audit so uploads can go public automatically.
4. Keep ≥7 ready episodes in the backlog (top up weekly).


## 2026-11-03T00:36:22+05:30 (2026-11-02T19:06:22Z) — Backlog: 30 more episodes (EP009–EP038)

- [x] 30 episode files added under `episodes/` (60–70 s each), validated; list in `episodes/BATCH_EP009-EP038.md`.
- Backlog now covers EP002–EP038 = 37 daily Shorts (~5 weeks).
- Next top-up due when ~7 ready episodes remain.


## 2026-11-18T22:04:00+05:30 — Analytics-led growth loop status

- [x] Read-only YouTube Analytics collection verified; latest run #19 completed successfully (GitHub Actions run 44341681018).
- [x] Latest artifact generated (artifact 14443188651); includes CSV, Markdown, SQLite and generated growth brief files.
- [x] Channel-specific growth brief generator and unit tests committed on `feat/youtube-growth-engine`.
- [x] Daily Short workflow updated to retrieve the latest successful analytics artifact and surface the brief in the run summary; advisory only.
- [x] Pull request opened: https://github.com/ambujkhanna/youtube-studio-automation/pull/1
- [ ] Merge blocked: GitHub currently reports PR mergeability as `dirty`; branch is 10 commits ahead and 56 behind `main`. Do not force-merge or overwrite newer main changes.
- [ ] Rebase/sync feature work with current main, resolve conflicts, rerun tests and daily-workflow dry run, then merge only after clean validation.
- Data-quality issue: latest report metadata coverage was 52.6%; repair unknown video/episode mappings before topic-level conclusions.
- Guardrails: no upload credentials, episode queue, publishing settings, schedule, or upload behavior changed. Growth brief does not auto-edit scripts or publish.


## 2026-11-18T22:12:00+05:30 — Latest PR readiness check

- [x] Confirmed `PROGRESS.md`, `CONVERSATION.md`, and `docs/GROWTH_ENGINE.md` are pushed to `feat/youtube-growth-engine`.
- [x] Rechecked PR #1 and branch comparison against `main`.
- [ ] Not ready to merge: PR is open but GitHub reports `mergeable=false`, `mergeable_state=dirty`; branch diverged (13 commits ahead, 56 behind main).
- [ ] Latest analytics workflow run #22 failed at token exchange with Google OAuth `invalid_grant: Token has been expired or revoked`. Artifact upload still ran, but it is not a fresh successful analytics collection.
- Next: user must rotate/reauthorize the AInation analytics refresh token and update only `YT_ANALYTICS_REFRESH_TOKEN` in this repo; do not change upload token. Then sync branch with main, resolve conflicts, run tests and daily-workflow validation, and merge only when clean.


## 2026-11-19 19:18 IST — Post-merge verification

- [x] PR #1 merged into `main` on 2026-11-18; merge commit `97c68a27362c54d0f46b9ca05c24a4a560b9b183`.
- [ ] Latest inspected daily Short workflow run #40 failed before Python dependencies, growth brief loading or rendering: system-package installation timed out after 15 minutes while installing ffmpeg/fonts. Retry/adjust apt installation and validate on a fresh runner.
- [ ] Latest observed analytics workflow run #25 failed with Google OAuth `invalid_grant: Token has been expired or revoked`. Rotate only this repo's `YT_ANALYTICS_REFRESH_TOKEN`; do not change upload token.
- [ ] Growth brief loader has a path bug: downloaded artifact files are nested under an artifact-named directory, but loader checks only `out/analytics/growth_brief.md` at root. Fix with recursive discovery/copy and test.
- [ ] Metadata coverage in last valid analytics report was 52.6%; repair unknown video/episode mappings.
- [ ] After token rotation, run analytics workflow manually and verify fresh CSV/MD/SQLite/growth brief artifact; then run a daily dry-run and confirm brief appears in the Actions summary.
- [ ] Recommendations remain advisory; no automatic script rewrite, upload or publishing changes.


## 2026-11-19 19:35 IST — Retry and integration fixes

- [x] Clarified prior token history: analytics worked in earlier successful feature-branch runs (#19). Subsequent runs #22–#27 repeatedly failed at Google OAuth refresh with `invalid_grant`; this is a new observed failure, not evidence original setup was wrong. Exact cause is not established by logs alone.
- [x] Fixed daily growth-brief loader to search recursively inside downloaded artifact subfolders, then copy Markdown/JSON to a stable path. Commit on main: `33731bfc73b673b463f04338133e589f58ee7e2f`.
- [x] Analytics workflow now triggers on main changes as well as legacy feature branch. Commit: `ffe548e5749322fa380adb95df99426ef7ca2d74`.
- [x] Increased system package installation timeout from 15 to 30 minutes. Commit: `1ca14e41fa03c14e598bca1233fed72fa6b62125`.
- [ ] Retry analytics run #26 still failed with `invalid_grant`; run #27 is still in progress at last check. A fresh analytics-only refresh token is needed if it also fails. Do not change `YT_REFRESH_TOKEN`.
- [ ] Validate loader end-to-end after a fresh successful analytics artifact exists. Daily production workflow was not manually dispatched; no video was published as part of this retry.
- Previous report metadata coverage: 52.6%; repair unmapped episode/video IDs.


## 2026-11-19 Analytics token recovery

- The user replaced the `YT_ANALYTICS_REFRESH_TOKEN` GitHub Actions secret in this repository. The upload secret `YT_REFRESH_TOKEN` was not changed.
- Retried the failed YouTube Analytics workflow (run attempt 2). Google OAuth refresh succeeded; analytics collection, channel-specific growth brief generation, and artifact upload all succeeded.
- Verified 7 analytics/growth unit tests passed in the workflow.
- Successful run: https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/44546163486 (artifact youtube-analytics-30).
- Remaining validation: confirm the next scheduled daily video workflow downloads the analytics artifact and displays the growth brief in its Actions summary. No daily video workflow was manually dispatched and no video was published as part of this recovery.


## 2026-11-19 21:30 IST — Current-main audit

- Re-fetched current `main` files rather than relying on earlier feature-branch or conversation copies.
- Confirmed `.github/workflows/daily-short.yml` includes recursive analytics-artifact discovery/copy and the manual `Dry run (render only, nothing uploaded)` action.
- Confirmed the current Short state file contains 18 distinct video IDs; historical analytics metadata coverage remains 52.6%. Do not guess mappings for older/untracked video IDs.
- Analytics token recovery remains successful (run `44546163486`); the analytics-only token is separate from upload credentials.
- No daily workflow was dispatched in this audit; post-fix end-to-end brief display remains unverified. No upload/publishing settings or episode state were changed.

## 2026-11-19 — Growth report unmapped-video review

- Downloaded and inspected the latest successful analytics artifact. AInation report: 20 rows, 18 mapped (90.0%); two unknown IDs remain: `uhSn_4CVPHQ` (138 views) and `ToSaTHNDoEg` (46 views).
- Added an explicit unmapped-video review list to the growth brief JSON and Markdown. Unknown IDs are linked for manual inspection and are never assigned to episodes automatically.
- Added regression test coverage and a lightweight pull-request unit-test workflow.
- PR #2: https://github.com/ambujkhanna/youtube-studio-automation/pull/2
- Validation/merge: waiting for GitHub Actions PR checks. Daily render-only dry-run remains unverified; no video was uploaded or published.


## 2026-11-19 — Growth review PR #2 merged

- [x] Inspected the latest analytics artifact: 20 rows, 18 mapped (90.0%); unknown IDs `uhSn_4CVPHQ` (138 views) and `ToSaTHNDoEg` (46 views).
- [x] Growth brief now exports unmapped video IDs/views in JSON and a linked Markdown review table; no speculative episode mapping is performed.
- [x] Added regression test and PR-only unit-test workflow. PR #2 merged: https://github.com/ambujkhanna/youtube-studio-automation/pull/2 (merge commit `3ee1e23adf1a66f5661af0a0ee7016e9fe3d58a1`); all PR test runs succeeded.
- [ ] Fresh analytics collection is blocked again: main push run `44561570026` failed with Google OAuth `invalid_grant`. Analytics tests passed; collection failed before growth brief generation. Upload token was not changed.
- [ ] AInation daily workflow has not yet had a post-timeout scheduled run observed; its latest known daily run `44364802528` predates the 30-minute timeout fix.
- [ ] Daily dry-run validation remains pending; no production workflow was dispatched as part of this work.


## 2026-11-19 — Analytics trigger noise reduction

- [x] Merged PR #3: https://github.com/ambujkhanna/youtube-studio-automation/pull/3 (merge commit `50f9031454c08c3ef8024697e9feec000cece90c`).
- Analytics push collection now runs only for analytics code/dependencies/tests, episode metadata state and the analytics workflow itself; documentation-only commits no longer trigger an OAuth refresh.
- Scheduled and manual analytics triggers remain enabled. Daily publishing workflows are unchanged.


## 2026-11-19 — Follow-up audit: current workflow status

- [x] Re-fetched current main versions of all three tracking documents and the Daily Short / analytics workflows before this update.
- [x] Confirmed PR #3's path filter is active; documentation-only commits will not trigger analytics collection. The latest analytics push runs after the merge still failed (CurioKids run 44562221268; AInation run 44562248765) and the earlier OAuth failure pattern remains unresolved. Do not change YT_REFRESH_TOKEN.
- [ ] AInation Daily Short workflow dispatch 44562499073 is currently in progress. GitHub's run summary does not expose the selected action input, so this audit cannot safely classify it as dry-run versus publish. Its job is still at the bounded system-package installation step; analytics brief loading and render/upload have not yet run. Do not infer that it is a safe dry-run.
- [ ] CurioKids daily post-fix dry-run remains unverified; no new CurioKids daily workflow dispatch was found in the latest 10 runs.
- [ ] Need a fresh valid YT_ANALYTICS_REFRESH_TOKEN in each repository, then a successful analytics collection followed by safe daily dry-run(s) to prove the growth brief appears in the Actions summary.
- Guardrails unchanged: no assistant-initiated video upload, publish, schedule change, episode-state edit or upload-token change.


## 2026-11-20 — Current operational status and episode-ID fix

- [x] Investigated Daily Short run 44562499073. It ran with action `Next video (scheduled)`, destination YouTube + Facebook + Instagram, and forced episode input `EP020`. Growth-brief loading succeeded, but rendering stopped before upload because `pick()` compared the uppercase workflow input to lowercase metadata ID `ep020` and raised `StopIteration`. No video was uploaded by this failed run; episode state reported “nothing changed”.
- [x] Fixed forced episode lookup to be case-insensitive and to report a useful error for unknown/ambiguous IDs. Added regression tests in `tests/test_daily.py`. PR #4 merged after CI passed: https://github.com/ambujkhanna/youtube-studio-automation/pull/4; merge commit `5505732787e5148bd9db0fcf4eab9d4aa338cf4b`.
- [x] The Daily Short growth-brief loader completed successfully in run 44562499073. It loaded the latest successful analytics artifact, but that report is stale until a new analytics collection succeeds.
- [ ] Latest scheduled analytics run 44603311245 failed with Google OAuth `invalid_grant` (“Token has been expired or revoked”). Reauthorize and replace only `YT_ANALYTICS_REFRESH_TOKEN`; leave `YT_REFRESH_TOKEN` unchanged.
- [ ] A safe post-fix daily dry-run is still pending. The available GitHub integration does not expose workflow dispatch; use Actions → Daily AInation Short → Run workflow → action `Dry run (render only, nothing uploaded)` and select `EP020` if validating the formerly failing path.
- No publishing behavior, tokens, schedule, or episode-state data was modified by PR #4.


## 2026-11-20 — Analytics refresh-token validation

- [x] User clarified that yesterday's update may have replaced the short-lived access token rather than the refresh token. User has now updated `YT_ANALYTICS_REFRESH_TOKEN` in both repositories.
- [x] Retried the previously failed analytics workflow jobs using the current repository secrets. CurioKids run 44606697918 completed successfully; AInation run 44603311245 completed successfully.
- [x] In both runs, OAuth collection, channel-specific growth brief generation, and report/database artifact upload succeeded. Analytics unit tests also passed. This validates the current analytics refresh tokens in both repositories.
- [ ] Safe Daily Short dry-run remains a separate pending validation; do not use the default scheduled/publish action.
- Upload credential `YT_REFRESH_TOKEN` was not changed. No video was uploaded or published by these analytics retries.


## 2026-11-20 — Follow-up analytics retry

- [x] Rechecked latest analytics runs. AInation push-triggered run 44724594920 had failed with OAuth `invalid_grant` before the user's refresh-token correction.
- [x] Re-ran that workflow (attempt 2) using the current repository secret; OAuth refresh, read-only analytics collection, growth brief generation, tests and artifact upload all completed successfully.
- [x] Together with successful retry 44603311245, this confirms the current AInation analytics refresh token is working. The upload secret `YT_REFRESH_TOKEN` was not changed.
- [ ] Safe Daily Short dry-run remains pending; select only `Dry run (render only, nothing uploaded)`, and for the previous episode-ID regression use `EP020`.


## 2026-12-04 — AInation visual explanation engine
- Started `feature/visual-explanation-engine` from current `main`.
- Added a dedicated `tokens` animated scene: text chunks appear progressively, the active chunk is highlighted, a scan/progress line advances, and the final token sequence is shown. This directly supports explanations such as tokenization instead of relying on a static document/puzzle icon.
- Registered `tokens` in the AInation episode validator and documented authoring guidance: visual beat target 2–4 seconds; avoid unchanged explanatory boards beyond 5 seconds except where the explanation warrants it.
- Preserved Dad/Teen, classic room, camera style, existing scene builders and 3D icon handling.
- Validation/rendering status: source-level change prepared; local renderer and GitHub Actions have not yet been run. A sample MP4 render is still required before calling the visual improvement verified.


## 2026-12-04T18:45:00+05:30 (2026-12-04T13:15:00Z) — AInation topic-specific road graphics
- Owner approved replacing generic green ticks/red crosses with meaningful illustrations and diagrams tied to the narration.
- Added a dedicated `road_scene` design in the visual-engine branch: moving road/car, lane markings, detected road users and signs; hazard mode adds animated rain, wet-road highlights, roadworks cones/barricades and unexpected-hazard visuals.
- Updated ep035 to use the existing self-driving-car hero artwork and the new road scenes for traffic detection and difficult conditions.
- Added validator registration and authoring documentation. Pending: syntax/episode validation, workflow render, artifact inspection and owner visual approval. Do not merge until the preview is reviewed.


## 2026-12-04 — Automatic visual planner
- Added deterministic topic-aware scene selection to custom-script conversion. Explicit author hints retain priority; planner handles scripts without hints.
- Scene families currently selected: road/traffic and driving hazards, water cycle, plant growth, tokenization, and input-process-output flows; conservative picture fallback otherwise.
- This first version is rules-based, not general semantic understanding. Pending syntax/episode validation and representative planner tests; no render is claimed yet.


## 2026-12-09 — Technical architecture visual engine (in progress)

- [x] Created feature branch \`feature/technical-architecture-visuals\` from the verified \`main\` head.
- [x] Added a reusable \`architecture\` board renderer: connected component cards, concise technical details, progressive reveals, highlighted active node and animated data packets.
- [x] Added deterministic RAG planning for two distinct diagrams: offline document ingestion/indexing and online query/retrieval/generation.
- [x] Added architecture schema validation, unit tests, documentation and the custom script \`scripts/what-is-rag.txt\`.
- [x] GitHub Actions CI passed on the latest PR head: planner checks, visual-engine validation and existing unit tests.
- [ ] Manually dispatch the Daily AInation Short workflow with action `Dry run (render only, nothing uploaded)` and script `scripts/what-is-rag.txt`; inspect the MP4 artifact for legibility, pacing and narration/diagram synchronization. The available GitHub connection can inspect runs but cannot dispatch workflows.
- [x] Opened PR #32 for owner review. Do not merge until the rendered output has been reviewed.
- [x] Updated the daily workflow so a render-only dry run does not commit episode state.
- Safety: no daily workflow was dispatched; no upload, scheduling, publishing settings, secrets or channel variables were changed.


## 2026-12-09 — Unified AInation visual storytelling engine consolidation

- Created `feature/visual-storytelling-engine` from the technical-architecture prototype branch.
- Consolidated the staged tokenization renderer and planner modes into the same branch as the RAG architecture planner/renderer.
- Preserved the tokenization sample script and documentation; combined regression coverage for RAG and tokenization.
- Deliberately excluded `custom/state.json` from the tokenization branch because it contained a dry-run render record, not a production source change.
- Both original feature PRs are being superseded by one consolidated PR; neither is being merged into `main`.
- Important: this is consolidation of the two prototypes, not completion of the new storyboard-driven engine. The current token and RAG renderers remain interim scene builders. Persistent scene state, fixed-coordinate graph layouts, draw/reveal actions and formal multi-lane architecture rendering remain to be designed and implemented.
- Next acceptance gate: CI plus actual render-only MP4 reviews for both tokenization and RAG. No publishing/upload workflow was dispatched.


## 2026-12-09 (Asia/Kolkata) — AInation editorial foundation started

- Created branch `feature/aination-editorial-foundation` from the current `feature/visual-storytelling-engine` integration branch (33 commits ahead of `main`, 0 behind at branch comparison).
- Updated `channels/aination-studio/channel.config.json` to reflect the confirmed professional AI/technology engineering audience, hybrid Shorts + detailed-video format, five content pillars, technical-depth requirements and evidence-led editorial rules. Existing publishing/privacy, metadata, budget and voice/brand settings were preserved. The config remains reference-only; live pipeline behaviour does not consume it.
- Added `docs/AINATION_EDITORIAL_PLAYBOOK.md` with the channel promise, audience, pillars, repeatable formats, technical-depth rubric, visual direction, research standards, idea scoring and approval gates.
- This is a strategy/documentation foundation only. No production renderer, script library, workflow, publishing setting, secret, credential or state file was changed.
- Not yet complete: audit/inventory of all 48 numbered Shorts, 8 long-form episodes and 20 custom scripts; first-series selection; storyboard schema; RAG pilot storyboard; rendered MP4 review.
- No local test suite or MP4 render was run in this step. Do not treat the visual engine as accepted.

### Next actions
1. Review the editorial playbook and confirm the positioning/depth rubric.
2. Inventory existing content (retain/deepen/rewrite/combine/retire with rationale) and map it to the five pillars.
3. Approve the first learning sequence and RAG pilot brief.
4. Define the storyboard data contract and deterministic layout tests before adding renderer complexity.
5. Render-only RAG proof; inspect the actual MP4 before further expansion.


## 2026-12-09 — AInation content inventory and RAG storyboard brief

- Inspected all numbered episode JSON entries ep002–ep048 (ep001 is represented in the episode README/pilot material), all eight long-form episode JSON files L01–L08, the episode/script README guidance, the 20 numbered AI-concepts scripts and the additional RAG/tokenization/SLM/local-inference drafts.
- Added `docs/AINATION_CONTENT_INVENTORY_AND_RAG_STORYBOARD_2026-12-09.md` with per-item initial dispositions, duplicate-topic warnings, a proposed professional engineering learning sequence, a RAG editorial gap list and a two-lane storyboard acceptance brief.
- Key finding: current numbered Shorts and long-form library is largely broad AI literacy/consumer-facing content. The 20 custom AI-concept scripts are the strongest technical seed set, but remain short dialogue drafts rather than source-backed technical packages.
- Repeated topics explicitly flagged include hallucinations, deepfakes, privacy, context/long-chat memory, RAG/PDF reading, agents and LLM/tokenization foundations.
- Recommended visual-engine proof order: RAG first (offline indexing + online retrieval/generation lanes), tokenization second (progressive split and ordered token sequence). This is a visual-engine test order, not a final publishing sequence.
- No existing content was changed or deleted. No tests, workflow dispatch or MP4 render was run. No state/secrets/OAuth/upload/schedule changes.
- Pending owner review: inventory dispositions and proposed learning sequence. RAG sources and storyboard schema still need implementation/fact-check before rendering.


## 2026-12-09 — RAG storyboard contract drafted

- Added `docs/AINATION_STORYBOARD_CONTRACT_V0.1.md`: explicit persistent object, directed connector, fixed lane/layout and narration-cued action contract; migration and acceptance rules included.
- Added `storyboards/rag-architecture.json`: first two-lane RAG storyboard draft with offline indexing and online retrieval/generation objects, cross-lane index lookup, context assembly boundary and optional reranking. Cue actions were aligned to the existing 12-line `scripts/what-is-rag.txt`.
- Added an initial research source register to the content inventory: original Lewis et al. NeurIPS paper, Microsoft Learn RAG guide, UK Government RAG workflow note and Microsoft Azure Architecture Center retrieval/reranking guide.
- Important limitation: storyboard JSON is a proposal/example only. The current production renderer does not consume it. No schema validator, renderer adapter, CI test or MP4 render has been implemented yet.
- Next: validate storyboard semantics (IDs, lanes, geometry, connector endpoints, action cue/line mapping and required RAG invariants); then implement a small adapter behind an opt-in path. Do not replace existing architecture renderer yet.


### RAG storyboard draft consistency check — 2026-12-09

- Parsed the JSON sample and checked unique IDs, lane references, normalized object bounds, connector endpoint references, action targets and action cue text against the current 15 spoken lines in `scripts/what-is-rag.txt`.
- Result: 12 objects, 13 connectors and 25 actions; no errors in those manual structural/cue checks.
- This was an inline consistency check only, not a committed reusable validator or CI test. It does not establish visual layout quality or renderer compatibility.


## 2026-12-12 — Branch and PR reduction checkpoint

- Completed the first low-risk consolidation step on the existing `feature/visual-storytelling-engine` integration branch; no new branch was created.
- Squash-merged PR #36 (documentation-only AInation end-to-end plan) into `feature/visual-storytelling-engine`: commit `9af0f2ca9833887df47fd748d7bc5fa077a8194a`.
- Squash-merged PR #37 (AInation editorial foundation, content inventory, reference-only channel config and RAG storyboard specification) into `feature/visual-storytelling-engine`: commit `55d75ca1afec895f25b944718c0f54fdc5ce741d`.
- PRs #36 and #37 are now merged/closed. Their source branches remain on GitHub because this GitHub connection does not expose a branch-delete operation; preserve them until branch-retirement can be completed safely.
- The channel config and RAG storyboard JSON were parsed successfully. The sample contains 12 objects, 13 connectors and 25 actions. This is structural JSON validation only; it does not validate renderer compatibility or visual output.
- PR #35 remains the single root visual-engine PR to `main`, still draft. PR #38 and #41 remain nested implementation work and require actual MP4 validation. No visual PR was merged to `main`.
- `main`, production workflows, publishing settings, secrets, OAuth, upload state and schedules were not changed. No workflow was dispatched and no MP4 was rendered in this cleanup step.
- Next: audit PR #35/#38/#41 dependency and rendered-output acceptance; then separately reconcile older growth/art PRs #10/#11/#23. Do not mix those independent workstreams into the visual engine.


## 2026-12-12 — Growth PR deduplication checkpoint

- PR #10 was reopened by the owner. Do not close until a requirement-by-requirement comparison and validation are complete.
- PR #10 remains open and unmerged. PR #11 remains open and must be independently rebased/reviewed; it is 40 commits behind `main` and contains substantial analytics/growth code, so it is not safe to merge as-is.
- PR #23 remains open as a separate weekly-art-discovery change. Its branch is 20 commits behind `main`; inspect and port/rebase separately before any merge.
- Open PR count in this AInation repository is now five: #11, #23, #35, #38 and #41. The three visual PRs are one dependency chain; growth and art discovery remain separate workstreams.
- Branch count is still 14. PR #36/#37 head branches remain after merge; PR #10 head branch remains active. The connected GitHub operations available in this session do not expose branch deletion; do not claim the branches were deleted.


## 2026-12-12 — Branch retirement audit

The current branch inventory is 14 branches. The available GitHub connector exposes branch search/create but no branch-delete operation, so no branch has been deleted. Based on live commit comparisons against `feature/visual-storytelling-engine`:

**Safe retirement candidates once a branch-delete action is available:**
- `feature/technical-architecture-visuals` — fully contained in the integration branch (0 commits ahead; 29 behind).
- `docs/aination-end-to-end-plan-2026-12` — its single documentation change is preserved by merged PR #36.
- `feature/aination-editorial-foundation` — its editorial/config/inventory/storyboard changes are preserved by merged PR #37.

**Keep for now:**
- `feature/tokenization-visual-storytelling` — diverged; includes a `custom/state.json` change intentionally excluded from integration, so inspect before retirement.
- `feature/visual-explanation-engine` — still contains unique episode/road-scene and renderer changes not shown as integrated.
- `feat/kinetic-transcript-styling-2026-12` — its styling plan is preserved, but two unique commits remain to inspect.
- `docs/channel-growth-roadmap-2026-11` — PR #10 is reopened; retain until all requirements and historical notes are reconciled with PR #11.
- `feat/shared-growth-audit-2026-11` and `fix/aination-weekly-art-discovery-2026-12` — active PR #11 and #23; keep until independently reviewed.
- `experiment/remotion-rag-poc`, `feature/aination-storyboard-runtime`, `feature/aination-narration-driven-visuals` — active validation/dependency work; keep.

Do not delete any branch based only on its name or PR closure. Recheck its head and preserved changes immediately before deletion.


## 2026-12-12 — Corrected PR #10 / #11 reconciliation

PR #10 was reopened by the owner. **Do not close it yet.** A static comparison of the current branch files shows:

- Topic radar: PR #10's filtering implementation is present in PR #11; PR #11 adds input normalization for direct callers. The radar test file is identical.
- Playlist planner: PR #11 contains the same AInation topic groups with expanded vocabulary, explicit manual-review handling and brand/product false-positive guards. Its tests add positive AI-topic and negative brand-term cases beyond PR #10.
- Growth test workflow: identical between the two branches.
- Growth roadmap: PR #11 has a substantially expanded roadmap and records analytics implementation/validation, owner language policy and remaining manual tasks. It is not evidence that every roadmap item is completed.
- PR #10 also has handoff/conversation log edits not represented as the same files in PR #11; these are historical status notes and must be checked for any still-relevant facts before retirement.

**Conclusion:** the core code scope of PR #10 appears carried forward and improved in PR #11, but the roadmap is not fully achieved and this was a static file comparison, not a fresh CI run or live analytics/artifact validation. Both branches are stale relative to `main` (PR #10 branch: 49 commits behind; PR #11 branch: 40 commits behind; both diverged). PR #10's own description says fresh CI and full-inventory playlist report were pending. PR #11's validation notes include historical passing runs but also a later branch-freshness correction and unresolved Reach Basic API/runtime limitation.

**Next gate before closing #10:** reconcile any still-relevant handoff/conversation facts, port any missing requirement, rebase the chosen growth branch onto current `main`, run the full growth test suite on the resulting head, generate/review the playlist report from current state, and verify analytics artifacts/known API limitations. Only then decide whether #10 is superseded and can close without losing required work. No PR closure or merge performed in this checkpoint.


## 2026-12-12 — Critical plan, pipeline and growth-PR review (/roast /devil /proscons /swot /factcheck /firstprinciples)

### Findings: AInation visual pipeline
- Run #48974439691 / artifact `daily-short-107` used branch `experiment/remotion-rag-poc`, commit `e9ef639988b3af66d9a2bdaa52841cec260cc3a6`, but executed the Python `episode_engine.py` + `finish.py` path. It is **not** evidence of a successful Remotion render.
- The prior review sampled 90 points at one-second intervals across the 89.728-second, 1080x1920 video; it did **not** inspect every one of the 2,153 frames. Do not describe it as exhaustive frame-by-frame inspection.
- Verdict remains **not approved**: architecture coverage and captions improved, but the diagram is undersized, paths/labels overlap around 46–55s, lower labels clip around 65–70s, and the visual sequence mostly reveals static elements rather than animating the data/process. Hosts still dominate technical content.
- The dedicated Remotion POC must be run independently and compared with the Python baseline using identical narration, script, vertical resolution and duration. Do not use the Daily Short workflow as proof of Remotion execution. No production-renderer decision until the Remotion artifact is inspected.

### Findings: growth roadmap and PR #10/#11
- Current PR #10 head: `069d89d1d0f82a859d0fb02e64d1dce3eaa546eb`; PR #11 head: `5503e6ff51cec296a12c144db321d3d26be60569`. Both are open/draft, GitHub reports `mergeable=false`, and neither head has a pull-request workflow run or combined status returned by the current check.
- Branch comparisons: #10 is 23 ahead / 49 behind `main`; #11 is 107 ahead / 40 behind. Both diverged. Historical CI run IDs in #11's description are not fresh validation of its current head.
- Requirement comparison: topic-radar tests and growth-test workflow are identical; #11 includes #10's radar filtering plus input normalization. #11's playlist planner expands #10's vocabulary and adds explicit manual-review/brand false-positive guards; its tests are a superset. #11's roadmap preserves the substantive AInation direction from #10 (Dad–Teen, 6 AI pillars, demonstration-first hooks, 40–55s as an experiment, topic/language playlists, related videos, Instagram bridge, verification/safety, no auto-publishing) and adds analytics/audit work.
- PR #10's remaining unique file changes are historical entries in `AInation_Studio_handoff.md`, `CONVERSATION.md` and progress notes; no missing functional requirement was identified in the reviewed source files. These notes have been recorded in the integration-branch handoff/audit trail. This is a static file-level reconciliation, not runtime proof.
- **Brutal correction:** PR #11's roadmap status says implementation/artifacts/CI are validated, but that wording overstates completion. Live Reach Basic remains unavailable (latest documented errors: HTTP 403 SERVICE_DISABLED, later HTTP 400 INVALID_ARGUMENT); playlist CSVs need regeneration after classifier fixes; publish timestamps need owner verification; Instagram review and controlled hook tests are pending; render-only checks are pending. Latest cited analytics are November 2026, not a current December baseline.
- **Devil's advocate:** closing #10 now would be defensible only as duplicate-PR cleanup, but it risks hiding an incomplete validation story and unique historical approvals. Keep it open until #11 is rebased/ported cleanly, tested on its new head, and current-inventory outputs are inspected.

### Decision and next execution order
1. Keep #10 open; do not merge either growth PR into `main`.
2. Treat #11 as the candidate consolidation branch, but do not merge it as-is. Rebase/port onto current `main` and resolve conflicts before any CI claims.
3. Run growth tests on the resulting exact head; record commit SHA and workflow run. Generate the playlist plan from current episode state and inspect manual-review/false-positive rows.
4. Generate fresh read-only analytics artifacts; label unavailable metrics honestly. Validate publish timestamps against YouTube before trusting age cohorts. No YouTube write actions.
5. Only after those gates, close #10 as superseded if no unique requirement or history remains unpreserved.
6. Separately, run the dedicated Remotion POC and inspect its own artifact. Fix diagram safe-area/scale/overlap first, then add narration-synchronized process animation. Keep visual-engine acceptance separate from growth-PR work.

### Review protocol
Use blunt assumption checks, opposing-case review, pros/cons or SWOT where useful, source/CI/artifact fact-checking, and first-principles acceptance criteria. Keep chat responses concise. A green pipeline status is not visual acceptance; a successful Python render is not a Remotion validation; a roadmap marked implemented is not complete while its acceptance gates remain open.
