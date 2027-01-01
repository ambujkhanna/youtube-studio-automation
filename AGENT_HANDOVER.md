Last updated: 2027-01-02T01:24:00+05:30

## 2027-01-02 — caption-band regression CI passed; preview #154 rendering

- Exact-input Growth Engine [#568](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/53190179545) passed; job log confirms **158 tests**.
- Exact-input Visual Explanation Engine [#543](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/53190179566) passed, including Python syntax, renderer contract, storyboard runtime, caption-layout tests, video-QC tests, storyboard audit and all-episode validation.
- Corrected portrait preview [#154](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/53190179505) has completed setup and free Kokoro model preparation and is currently in `Render and QC only`. No artifact is available yet. The renderer input is the portrait caption-band fix from `3f18c23`; the regression test is in `e599468`.
- Do not mark the caption adjustment visually accepted until #154 completes and the full video is sampled/reviewed. If it passes, inspect bottom safe area, host feet/legs, two-line caption groups, board text, answer/citation and CTA.
- The preceding #153 visual review remains valid: context arrows clear the passage copy, all seven evidence stages and Dad–Teen/AInation continuity are intact. Caption placement was the only concrete remaining polish issue.
- Documentation and PR #35 are current through the latest docs commits. PR #35 remains open/draft; branch remains heavily diverged (746 ahead / 3 behind main before this docs-only update), with the three main-only changes confined to `episodes/state.json`. No merge/rebase/force-push/state reconciliation/publishing. Tokenization remains deferred.

---
Last updated: 2027-01-02T01:22:00+05:30

## 2027-01-02 — portrait caption clearance follow-up (render pending)

- Preview #153 review confirmed the context-arrow correction: both question and retrieved-passage arrows enter the LLM card without crossing the evidence copy. The remaining visible polish issue is the portrait caption band overlapping lower torso/leg artwork in some frames.
- Implemented a targeted portrait-only caption adjustment: `pipeline/caption_layout.py` now exposes `SHORT_CAPTION_MARGIN_V = 220` and `short_form_ass_style()`; `pipeline/finish.py` uses the helper for the portrait ASS style. Widescreen caption geometry remains unchanged. This moves captions lower while retaining a 220 px bottom margin; visual confirmation is pending.
- Added `test_portrait_caption_style_uses_lower_safe_band` and extended the AST import guard in `tests/test_caption_layout.py`. Commits: `d1d8e28` (helper), `3f18c23` (renderer use), `e599468` (regression test).
- Exact-input CI is running: Growth Engine [#568](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/53190179545) and Visual Explanation Engine [#543](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/53190179566). Corrected portrait preview [#154](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/53190179505) is also in progress; no artifact yet. It must be inspected before claiming the caption adjustment works.
- Before this docs-only refresh, compare was 741 ahead / 3 behind `main`; main SHA `ca0d7a66d336e574925a1644cacf91317a8f3381`, merge base `9b40a195ae4c06a844c27a484dd1aa6d93afe399`. The three main-only commits are confined to `episodes/state.json`; preserve rather than overwrite/reconcile automatically.
- PR #35 remains open/draft. PRs #36/#37/#38 are merged into the feature workstream. No rebase, merge, force-push, retarget, publishing or production-state change. Tokenization remains deferred pending owner acceptance of the RAG pilot.

---
Last updated: 2027-01-02T01:17:00+05:30

## 2027-01-02 — preview #153 completed and visually reviewed

- Corrected portrait preview [#153](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/53024559130) completed successfully from renderer head `72aed8a6d69fad203596b8520fb1b567551e6d2c`. Private artifact `aination-preview-153` (ID `18354408295`, 35.91 MB; SHA-256 `882934ccc7a7d24c560563d02ea48d02a6cbe806d731111a0a8fac5f6b24faa0`) expires 2027-01-07T19:34:26Z.
- MP4 metadata: 81.024 s, 1080×1920, 24 fps, H.264 video + AAC audio. Render log records 14 Dad–Teen dialogue lines and 77.5 s total TTS; the closing CTA uses weighted word-timing fallback, so independent ASR/word-level synchronization verification remains open.
- Systematic visual review: extracted and inspected 81 frames at 1 fps across the complete timeline, plus full-resolution crops at representative source/caption, context and grounded-answer moments. All seven evidence stages are present in order: source document, viewer question, index search, selected passage, app context assembly, grounded answer/citation, retrieval-miss caveat. Dad–Teen character continuity, room and AInation branding are preserved.
- The context-stage geometry correction is visually verified: the purple question arrow and green retrieved-passage arrow enter the LLM card through clear channels; neither overlaps the passage copy. The context question and passage remain legible at full resolution. The 30-day answer and Travel Policy §4 citation are especially clear.
- Remaining visual polish: burned-in captions cross the hosts' lower torso/leg area in some frames, and two-line caption groups can obscure more of the character artwork. They do not obscure the teaching board or its evidence text in inspected frames. This is a review note, not a reason for another speculative geometry change.
- Renderer logs confirm `storyboard sidecar: skipped; case-study boards are authoritative`, as intended for this evidence-led script. TTS line timing is logged; one final CTA line uses weighted fallback, so do not claim independently verified word-level sync.
- Preview workflow safety confirmed from the YAML and completed job log: `contents: read`, `actions: read`, free Kokoro, `python pipeline/daily.py --dry-run`, render/QC-only, and private seven-day artifact upload. Log explicitly says `Rendered + QC passed (not uploaded)`. No public YouTube/social publishing or persistent production-state commit occurred.
- Exact-head Visual Explanation Engine run [#531](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/53024559076) passed: syntax, architecture renderer contract, storyboard runtime, caption layout, video QC, storyboard audit, Rattle registration, baseline visual fixes and all-episode validation. Growth run #561 (158 tests) is a prior nearby-head pass, not represented as an exact-head run for #153.
- Fresh compare: feature branch is **733 commits ahead / 3 behind** `main`; current main SHA `ca0d7a66d336e574925a1644cacf91317a8f3381`, merge base `9b40a195ae4c06a844c27a484dd1aa6d93afe399`. PR #35 remains open/draft. PRs #36/#37/#38 are merged into the feature workstream. Do not rebase, merge, force-push, retarget or reconcile state files automatically.
- Status: #153 is the strongest exact-default short candidate and the context-arrow fix is visually confirmed, but formal owner acceptance is still pending. Keep PR #35 draft and tokenization deferred. No production-state or publishing changes.

---
## 2027-01-01 follow-up — renderer wiring and regression CI

- The first context-clearance test revision imported `pipeline/scenes.py` directly and failed in lightweight CI because `skia` is not installed in the unit-test environment. This was a test-harness dependency mistake, not a renderer failure. Replaced the import with an AST-only source assertion in `cd3f3aa` and made file reading resource-safe in `0375551`.
- Corrected renderer wiring is in `72aed8a`: both package-relative and direct-execution import paths now load the geometry constants; both context arrows and their moving packets use the safe start/end coordinates. The prior `8770376` commit only added the scale constant and did not yet wire the arrow positions; it is superseded.
- Exact-head Visual Explanation Engine run [#536](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/53024730894) passed. Logs confirm 7 `test_case_study_context.py` tests, including the renderer-source guard and geometry-clearance assertions. Growth Engine [#561](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/53024730895) passed (158 tests). Earlier failures #533/#558 were caused by the temporary `skia` import in the test and are superseded by these passes.
- Fresh portrait preview [#153](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/53024559130) is queued behind intermediate preview #152; no artifact is available yet. #153 was triggered by the corrected renderer commit and is the required visual check for the arrow clearance. Do not treat #152 as acceptance evidence because it predates the final arrow wiring.
- Read-only YouTube Analytics run [#146](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/53024730982) is still in progress after the test fix; its analytics collection is not part of the RAG acceptance gate. The 16:9 comparison run #46 is also in progress and is separate from portrait acceptance.
- Current compare: **728 ahead / 2 behind** `main`, merge base `9b40a195ae4c06a844c27a484dd1aa6d93afe399`. PR #35 remains open/draft. No rebase, merge, force-push or state-file reconciliation. Tokenization remains deferred.

## 2027-01-01 — short RAG preview #151 review and context-clearance fix

- Corrected exact-default preview [#151](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/52822507702) completed successfully on `feature/visual-storytelling-engine` at source commit `1f1f98f8134e8dc355d67d15b10439207cbbfbd4`. Private artifact `aination-preview-151` (ID `18270532966`, 36.1 MB; expires 2027-01-06 19:30 UTC) was downloaded and inspected.
- Media: 81.024 s, 1080×1920, 24 fps, H.264 + AAC stereo. TTS line timing totals 77.5 s; all dialogue lines have line-level intervals, with the final Dad CTA using weighted word-timing fallback. No independent ASR/word-level sync audit was performed.
- Inspected all 81 whole-second timeline samples and full-resolution crops for question, evidence, context, answer and caveat. Seven stages and Dad–Teen/AInation room continuity are present. The 30-day answer and Travel Policy §4 citation are visible. The context-stage packet arrows intrude into the retrieved-passage text after the 1.28× illustration scale; this is a concrete layout defect, not a general polish guess.
- Fixed the context packet lane: `40b66fd` adds explicit geometry constants, `c82428b` adds a regression test requiring at least 6 px text clearance and 15 px model-card clearance, and `8770376` routes both arrows and packet dots through the corrected lane. This is feature-branch-only. Exact-head CI/render results for these commits have not yet been returned; the visual correction remains unverified until a fresh MP4 is inspected.
- Preview workflow remains isolated: read-only permissions, free Kokoro, `daily.py --dry-run`, and private artifact-only upload. The job log says “Rendered + QC passed (not uploaded)”; no YouTube/social publishing step or persistent production-state commit ran.
- Live compare after the three fix commits: feature branch 719 ahead / 2 behind `main`; merge base `9b40a195ae4c06a844c27a484dd1aa6d93afe399`. PR #35 remains open/draft. Do not rebase, merge, force-push or reconcile state files automatically. Tokenization remains deferred until the RAG pilot is accepted.

## Exact-head CI and follow-up render — 2026-12-26

- Added feature-branch push triggers to the visual-engine and growth-test workflows so GitHub API commits receive CI coverage. The visual workflow now compiles `pipeline/case_study.py` and runs `tests/test_case_study_context.py` in addition to its existing renderer/storyboard checks.
- Visual-engine run [#51839625038](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51839625038) passed on the latest workflow commit; syntax checks, case-study context contract, architecture/storyboard/caption checks and episode validation all completed successfully.
- Growth run [#51839602998](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51839602998) passed; all 80 unit tests succeeded.
- The typography follow-up preview [#129](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51839463116) is still running at the render/QC step. No artifact is available yet; inspect it before closing the phone-readability gate.
- Current feature head after workflow/doc updates: `52bea597b6f8e2ac342e770dec3536e85a2387ba`. Current compare against `main`: 599 ahead / 284 behind (diverged). PR #35 remains open/draft/not mergeable; PRs #36/#37/#38 are merged into the feature branch. No integration or state reconciliation attempted.

---

## RAG evidence preview #128 visual QA and phone-readability correction — 2026-12-26

- Reviewed the complete 75.989-second, 1080×1920, 24 fps MP4 from [preview run #51253123227](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51253123227), artifact `aination-preview-128` (ID `17629776072`; expires 2026-12-30). Sampled the full timeline at 1 fps (76 frames) and inspected full-resolution board crops at representative document, evidence, context, answer and caveat stages.
- All seven authored stages are present in the intended order. Dad, Teen, AInation branding and the room remain visually consistent. The query-to-index, passage highlight, paired question/evidence inputs converging on the LLM, cited 30-day answer and retrieval-miss warning are all visible. No board/footer collision was found in the inspected crops. Runtime is within the 60–90 second target.
- Captions are high-contrast and readable, although they overlay the characters' torso/leg area during dialogue; they do not obscure the teaching board. Stage transitions and character gestures provide some motion, with query packet movement, evidence sweep, context convergence and citation reveal.
- **Visual gate remains open:** the context-stage question and passage copy uses 17–22 px minimum sizes, which becomes too small on a typical phone viewport. The board is otherwise legible, but this stage needs a larger type floor before acceptance. The context graphic represents the app pairing the question and retrieved passage before sending them to the LLM; it does not show a separate app icon.
- Implemented a small typography correction on the feature branch: shared context font-size contract in `pipeline/case_study.py`, larger context-stage label/copy in `pipeline/scenes.py`, and a regression test enforcing a 22 px minimum in `tests/test_case_study_context.py`. Commits: `f9ead83`, `9d5a59d`, `d8d787e`. A fresh render and exact-head CI are required to validate the change; do not accept #128 as the final render.
- The isolated workflow remains artifact-only: read-only repository permissions, free Kokoro, `daily.py --dry-run`, private artifact upload, and no production-state commit or public publishing. PR #35 stays open/draft/unmerged; PRs #36/#37/#38 are merged into the feature branch. Current main/feature divergence is substantial; no rebase, merge or force-push.
- Keep tokenization deferred until the updated render passes phone-size review and the owner explicitly accepts it.

---

## Direction correction and next RAG validation — 2026-12-23

- The repository's owner-direction record in `AINATION_REMAINING_WORK_2026-12-13.md` is authoritative for this pilot: **use an evidence-led case study, not an architecture diagram**. The required sequence is source document → viewer question → search query → selected passage → model context → cited answer → retrieval-failure caveat. This supersedes the architecture-first follow-ups below for the RAG pilot.
- Run [#51147717981](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51147717981) completed successfully and produced artifact `aination-preview-127` (artifact ID `17587340566`), but it rendered `scripts/what-is-rag.txt` with the architecture sidecar. It is therefore **not the current pilot acceptance artifact**. It has not been visually reviewed in this session.
- Exact PR-head checks for `f1df08159dfae3e503bab4af388560654f34fc4b` passed: Visual explanation engine #51147807605, automatic visual planner #51147807529, Growth engine #51147807403.
- The evidence-led script `scripts/what-is-rag-evidence.txt` already defines seven illustrative, cue-driven screens. Existing case-study renderer draws concrete visuals (policy document, person/question bubble, moving query into index, highlighted retrieved passage, question+passage converging into LLM, cited answer, retrieval-miss warning). The context footer suppression and illustration-upshift fixes are present in the renderer.
- Corrected the isolated preview workflow default to `scripts/what-is-rag-evidence.txt` (including the manual-dispatch default and fallback). The workflow remains read-only, uses free Kokoro, runs `daily.py --dry-run`, and uploads only a short-lived private review artifact; no public publishing or production-state commit.
- **Acceptance remains OPEN.** The downloaded architecture artifact #127 is superseded and not acceptance evidence. The new evidence-case-study render must be inspected at phone size before any visual pass is claimed. If visual inspection is unavailable, document that limitation and do not claim acceptance.
- PR #35 remains open/draft/unmerged. Feature branch remains `feature/visual-storytelling-engine`; do not rebase, merge, publish, or touch production state. Keep tokenization deferred until this evidence-led RAG pilot is reviewed and owner-approved.

---

## RAG architecture preview #124 review and packet-motion follow-up — 2026-12-23

- Downloaded and reviewed artifact `aination-preview-124` from [run #50883349668](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/50883349668), source `3e449436fd7ed326f469c965ee80fefe00924519`. MP4 is 1080x1920, 24 fps, 82.837 seconds with audio. Inspected 83 one-second samples across the full timeline and full-resolution board crops at 20, 42, 55 and 64 seconds.
- The persistent architecture sidecar is selected. The offline source/chunk/embed/vector-index flow, online query/retriever flow, shared index bridge, context/application assembly, LLM and answer are present. Dad–Teen, room and AInation branding remain intact. Board labels are legible in full-resolution crops, and the video is within the 60–90 second target.
- Visual acceptance remains OPEN: the rendered explanation still reads primarily as a clean icon-and-arrow architecture diagram rather than rich process animation. Nodes appear progressively and a small amber packet moves along newly revealed connectors, but its single brief dot is too subtle in the complete portrait composition. Do not describe this as a full visual-storytelling pass.
- Implemented a more visible packet treatment: a 1.6-second flight with a short luminous directional tail, warm outer glow, bright core and white centre. Added `packet_trail` helper and regression coverage. Commits: `d071a8b` (renderer) and `d10b179` (initial test).
- CI on `d10b179` exposed only floating-point exact-equality in the new trail test (expected 56.0/28.0; computed values differed by floating precision). Updated the assertion to use per-coordinate tolerance in `968a654`. Visual-engine run [#51147592162](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51147592162) and Growth run [#51147592178](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51147592178) failed on that test; planner [#51147592342](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51147592342) passed. The tolerance correction has been pushed; confirm its CI before treating the tests as green.
- Render #125 [run #51147553698](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51147553698), pinned to renderer commit `d071a8b`, was in progress. Render #126 [run #51147574741](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51147574741), pinned to `d10b179`, was queued. The tolerance-only follow-up is expected to trigger another isolated preview through the workflow path filter. Inspect the newest artifact before accepting packet visibility.
- Render workflow was rechecked from YAML and run #124 job log: `contents: read`, `actions: read`; free Kokoro; `daily.py --dry-run`; log says `Rendered + QC passed (not uploaded)`; only private seven-day review artifact upload. No YouTube/social publishing or persistent production-state commit step.
- Live branch compare as of 2026-12-23: feature head `3490159a36c7fbeac030724e1e83b8aa255ad303` was 564 commits ahead and 10 behind `main`; latest main-only commits include daily/weekly state updates through 2026-12-21. Do not rebase or merge while visual acceptance remains open. PR #35 remains open/draft; PRs #36/#37/#38 are already merged into the feature branch.
- Next: verify CI on `968a654`; review newest render for clearly visible directional packet motion at phone scale; then improve actual process illustration (document pages visibly chunking and embedding/vector representations) rather than merely adding more diagram labels. Keep tokenization deferred.

---

## Current architecture preview queue — 2026-12-19

- Latest push-triggered architecture preview: [run #50369976933](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/50369976933), pinned to script update commit `5e2062b736a33a976d105f156fc7c0b62ed3ddea`; status was pending at the latest check. No artifact is available yet.
- Earlier evidence-case-study preview #50369318813 remains in progress and is ahead in the single preview concurrency queue. It is not the architecture acceptance render. Superseded queued runs #50369779098 and #50369914870 were cancelled before starting; no MP4 artifact was produced by those attempts.
- Preview workflow now has only the feature-branch push trigger plus manual dispatch, avoiding redundant PR preview events. PR CI workflows remain active and green on the recent code revisions.
- Next: wait for run #50369318813 to finish, then run #50369976933; download the resulting architecture artifact and review the full timeline at phone size. Do not mark accepted before visual review.

---

## Preview queue correction — 2026-12-19

- Several preview attempts were cancelled before starting because the same concurrency group was shared by both `push` and `pull_request` events. The isolated preview workflow now runs only on pushes to the feature branch (manual dispatch remains available); the redundant PR trigger was removed in commit `cc1f923`. CI workflows still run on PR events.
- The next architecture preview is [run #50369914870](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/50369914870), currently pending behind the earlier render #50369318813. Its intended script is `scripts/what-is-rag.txt`, using the persistent architecture sidecar. No artifact is available yet.
- Script narration now explicitly names offline indexing, persistent vector storage and online retrieval; metadata description was aligned in commit `5e2062b`. Existing sidecar cue words were preserved.

---

## RAG architecture script clarification — 2026-12-19

- Updated `scripts/what-is-rag.txt` in commit `2c8d72e` to explicitly name the **offline indexing phase**, persistent vector database, and **online phase** while preserving the exact storyboard cue words (`documents`, `chunks`, `embedding`, `vector`, `metadata`, `indexed`, `query`, `embedded`, `retriever`, `similarity`, `rerank`, `context`, `assemble`, `language model`, `generates`). The sidecar remains the existing narration-synced `storyboards/rag-architecture.json`.
- Preview for this script is queued as [run #50369779098](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/50369779098); it is waiting behind the earlier evidence-script render #50369318813. No new architecture MP4 is available yet.
- CI checks remain green for the latest docs/code head; visual acceptance still requires the architecture artifact and full timeline review.

---

## Branch drift and state reconciliation — 2026-12-19

Live compare for PR #35: feature head `1dce09df70769e19d79cb7deb5ead2e6587f4ca9`; PR base snapshot `ef1b32424bbbda066ed9a570f92ed7debf34785c`; current `main` `362a332e503c31c2a62e0193d68a581f74b37990`. The feature branch is **457 commits ahead and 8 commits behind** current main. The eight main-only commits are daily/weekly state updates (2026-12-13 through 2026-12-18), not renderer code.

Compared `custom/state.json` on both refs: feature-only key is `s-what-is-rag`; main-only key is `s-trend-2026-12-18-which-ai-is-the-smartes`; no shared episode records differ. Any future integration must preserve both keys and revalidate the state JSON. Do not blindly rebase or change PR base while visual acceptance is open.

PR dependency refresh: #36 and #37 are merged into the feature workstream; #38 is also merged into `feature/visual-storytelling-engine`. PR #35 remains open/draft against main. There is no active #36/#37 dependency chain to merge separately.

---

## Direction correction — restore the authored RAG architecture storyboard (2026-12-19)

The evidence-case-study render (#50144398895 / artifact 94) confirms that stage illustrations exist, but they remain small board diagrams and do not explain the complete RAG lifecycle. The repository already contains a more appropriate narration-synced architecture storyboard at `storyboards/rag-architecture.json`, authored for `scripts/what-is-rag.txt`. That storyboard explicitly separates offline document extraction/chunking/embedding/indexing, online query embedding/retrieval, the shared vector-index bridge, application context assembly, LLM generation and answer output. Its cue actions align to the 14-line architecture script, and existing tests validate its geometry, connector topology, cue phrases, persistent horizontal pan and staged reveals.

The case-study path intentionally bypasses this sidecar (`load_for_episode` skips sidecars when any case-study board is present); this explains why the complete offline/online architecture was absent from artifact 94. To restore the previously intended graphic explanation, the isolated preview workflow now defaults to `scripts/what-is-rag.txt` and includes that script in its push path filter (commit `95296ba`). The evidence-led case-study script remains available as a separate alternate, but it is no longer the default RAG architecture acceptance target.

- Visual-engine, planner and growth checks passed on the context-footer fix (run set #50369335074 / #50369335077 / #50369335089).
- Render of the earlier evidence script was still running at run #50369318813; it does not validate the architecture storyboard.
- Fresh render of the restored architecture script is queued at [run #50369502012](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/50369502012). No artifact exists yet. Inspect that artifact before acceptance.
- The render workflow remains read-only/artifact-only; no publishing credentials or production mutation steps were added.

Acceptance target for the next artifact: show offline indexing and online retrieval as distinct phases; preserve the vector index across the pan; visibly connect query embedding to the retriever and the indexed vectors to retrieval; show the application joining the question and selected context before the LLM; animate connectors/data packets in sync with the dialogue; keep all cards readable and non-overlapping at phone size; preserve Dad–Teen and studio identity. Do not merge or resume tokenization until this is demonstrated in the MP4.

---

## Latest artifact review — run #50144398895 / artifact 94 (2026-12-19)

- Exact source: `feature/visual-storytelling-engine` at `1ed4f65df941df639bb424234de1d7bb7ade0ada`; script `scripts/what-is-rag-evidence.txt`; Kokoro TTS; 1080×1920, 24 fps, 75.958 sec, audio present.
- Render-only safety was rechecked from workflow YAML and job logs: `contents: read`, `actions: read`; no publishing credentials, no YouTube/social upload or scheduling step, no persistent state commit; only a seven-day review artifact is uploaded. `daily.py --dry-run` writes only to the ephemeral runner checkout. Render log confirms “not uploaded”.
- Reviewed 76 timeline samples at 1-second intervals plus full-resolution board crops at 7, 19, 29, 38, 46, 55 and 67 seconds.
- Positive: Dad–Teen, room and AInation identity are preserved. Stage illustrations are present (document, user question, vector index/search, selected passage, context-to-LLM, cited answer, retrieval miss); moving query/selection/converging packets are visible. The prior claim that this artifact was entirely text-only would be inaccurate.
- **Confirmed layout defect:** the generic supporting footer repeats the full question+passage beneath the context cards, visibly colliding with the cards at 38s. The search-stage footer also crowds the INDEX label at 19s because the enlarged illustration group is vertically centred too low. This makes the board feel cluttered and the visual hierarchy weaker.
- **Correction committed, awaiting CI/render:** `48a451c` adds a pure footer-selection helper that suppresses duplicate context copy; `a91daa5` shifts the illustration group upward to preserve footer clearance; `68af0db` adds unit tests for context-footer suppression and ordinary-stage footer retention.
- Current correction status: implemented, not yet CI- or MP4-validated. Next: inspect the new CI and isolated preview for this code head, then compare the context/search crops against artifact 94.
- Broader visual acceptance remains OPEN: illustrations still read as small board diagrams rather than a sustained, full-screen technical explanation. Offline document ingestion/embedding is not yet separately visualized; the shared vector index is only implied by the online search stage. The next visual iteration should make offline indexing and online retrieval distinct, connected phases with a clearly persistent vector-store bridge, and show application context assembly as a visible operation. Do not call the current pilot accepted.
- TTS logs show weighted word-timing fallback on the search and caveat lines. Captions are visible in the rendered MP4; verify their timing and line-level alignment again only if TTS/cue code or the script changes.

---

## Latest run #49383560849 review and follow-up — 2026-12-15

- Run #49383560849 used `feature/visual-storytelling-engine` at `f80492e`, Dry run, `scripts/what-is-rag-evidence.txt`, and Motion Canvas preview disabled. It completed successfully; the main MP4 passed automated QC (1080×1920, 24 fps, 63.333 sec, audio).
- Reviewed the timeline at two-second intervals in a cloud sandbox. Earlier cue starts moved the stage cards sooner, but some empty transition frames remained. The expanded MODEL CONTEXT sentence also shrank to unreadable text.
- Commit [5bcf527](https://github.com/ambujkhanna/youtube-studio-automation/commit/5bcf5271fd43a6aea1a2c85c76d1422d62f7b2b0) registers case-study card elements from their actual reveal cue so the existing board bridge can retain the prior card until that reveal. It also lays out the context query and passage as separate readable sections.
- **Status: implemented, not output-validated.** No tests or render have run after 5bcf527. Next: dry-run the same script on the updated branch and visually check transition continuity and context-card legibility.

## Run #49381197839 result and cue-normalization fix — 2026-12-15

- Run #49381197839 used branch `feature/visual-storytelling-engine`, commit `04a265e`, action Dry run, script `scripts/what-is-rag-evidence.txt`, and Motion Canvas preview disabled.
- It failed before rendering. The episode validator rejected cue `file` because the spoken word is curly-quoted as `“File`; both validator and renderer previously stripped only straight punctuation.
- Commits [480e49d](https://github.com/ambujkhanna/youtube-studio-automation/commit/480e49d3fc9052e7a7ea149378f49d71a93e2cfd) and [688f657](https://github.com/ambujkhanna/youtube-studio-automation/commit/688f6570effa500ded0e48ab1b9477ccf9db0c75) normalize Unicode punctuation at cue-token edges in validation and timing lookup.
- **Status: fix pushed, not rendered or tested.** The failed run does not validate the cue timing or visual output. Rerun the dry run on the latest branch head after these commits.

## Additional fixes while run #49381197839 is running — 2026-12-15

- The MODEL CONTEXT card now shows the actual question and retrieved passage instead of a generic placeholder (commit [6646ab6](https://github.com/ambujkhanna/youtube-studio-automation/commit/6646ab66b409953249747af7a8329b50adbf12ed)).
- The workflow input and render log now state that the Motion Canvas output is a fixed silent demo, independent of the selected script and narration (commits [8827999](https://github.com/ambujkhanna/youtube-studio-automation/commit/8827999d3a4559b890ee287bc40c76f9ed73ed06), [31a39fa](https://github.com/ambujkhanna/youtube-studio-automation/commit/31a39fad19b419489faafc3c8a244cbd9f4ba5ba)).
- These changes landed after run #49381197839 started; it remains pinned to commit `04a265e` and validates only the earlier cue-timing change. The context-card and preview-label changes remain unvalidated.

## Independent case-study content improvement — 2026-12-15

- Commit [6646ab6](https://github.com/ambujkhanna/youtube-studio-automation/commit/6646ab66b409953249747af7a8329b50adbf12ed) changes the MODEL CONTEXT card from the generic phrase “Question + selected passage” to the actual question and retrieved policy passage. This gives viewers a concrete view of what is sent to the model.
- This edit landed after run #49381197839 started, so that run will not contain this card-content change. It does include the earlier cue-timing fix at commit 891ffd9.
- **Status: implemented, not output-validated.** Confirm line fit on the next render before generalizing.

## Latest implementation — 2026-12-15

- Commit [891ffd9](https://github.com/ambujkhanna/youtube-studio-automation/commit/891ffd95c3192075fd559e64a4248abc9952fd7b) moves the seven evidence-card reveal cues to the beginning of their spoken beats in `scripts/what-is-rag-evidence.txt` (document, question, search, evidence, context, answer, caveat). This targets the long blank-board waits in run #49374843517.
- **Status: implemented, not output-validated.** No tests or render have been run for this edit. Next: render this exact script on the updated branch and check whether the card appears with the narration and the blank holds are gone.

## Branch drift — 2026-12-15

PR #35 remains open/draft/unmerged, base `main`. Live compare shows `feature/visual-storytelling-engine` is diverged: 378 commits ahead, 3 behind. PRs #36, #37 and #38 have already been merged by the owner; no active dependency chain remains. Do not blindly rebase. Inspect the three main-only commits and reconcile the feature-branch `custom/state.json` deliberately before any integration. No integration action was taken.

## Latest render review — run #49374843517 (2026-12-15)

- Run: https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49374843517
- Checked out `feature/visual-storytelling-engine` at `9514b5d01212b26190eff1be72417fc7ba65f9f3`.
- Inputs verified in logs: `Dry run (render only, nothing uploaded)`; `scripts/what-is-rag-evidence.txt`; `MOTION_CANVAS_PREVIEW=1`; no explicit episode ID. Job succeeded; output was `s-what-is-rag-evidence`.
- Main MP4: 1080×1920, 24 fps, 63.333 sec, with audio. Reviewed the timeline at 2-second intervals and a full-resolution board crop.
- **Assessment:** the evidence-led, staged case study removes the dense architecture diagram and crossing connectors. Key passage text is readable at full resolution. This is a clear improvement and the right visual direction. Large blank-board waits remain around 10–14 sec, 22–24 sec and 30–36 sec; stage reveals need to line up more closely with the question/explanation. Keep output acceptance open until pacing and transitions are refined.
- Motion Canvas artifact remains a separate 16.533-sec silent, hard-coded pilot; it is not script- or narration-synchronized and is not the main MP4.
- Next implementation: adjust cue timing and board holds to prevent blank, stalled visuals; keep the evidence-card treatment and review another render. No new video library is needed for this fix.

## Corrected persistence validation — 2026-12-15

- Current code head: `02df08a54760e9f8e101eb5d08d306009721fa2c` (subsequent documentation commits may move the branch head).
- First preview attempt [#49377501617](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49377501617) failed at validation because held boards retained stale spoken cues. Fixed in `02df08a` by stripping cue metadata from held copies; the visual screen/stage still persists.
- Visual engine [#49378139902](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49378139902) passed; growth engine [#49378140326](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49378140326) passed; automatic visual planner [#49378140017](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49378140017) job passed.
- Isolated render preview [#49378139985](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49378139985) was still running at the last check. Download and inspect its artifact before declaring the persistence fix validated.
- No artifact exists from failed preview #49377501617. See `docs/RENDER_QA_2026-12-15.md` for failure details and the next review gate.

---

## Current execution snapshot — 2026-12-15

- Active visual work remains PR [#35](https://github.com/ambujkhanna/youtube-studio-automation/pull/35), branch `feature/visual-storytelling-engine`, base `main`; it is open, draft and unmerged.
- The correct evidence-led RAG pilot was rendered by isolated preview run [#49374294358](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49374294358) from `scripts/what-is-rag-evidence.txt`, checked-out head `9514b5d01212b26190eff1be72417fc7ba65f9f3`. Artifact `aination-preview-31` (ID `16801477496`) contains a 1080×1920, 24 fps, 75.989-second MP4 with audio.
- A 1 fps review of all 76 timeline seconds found the evidence-led app-screen treatment, Dad–Teen continuity and caption emphasis are materially improved. Full-resolution screen copy is readable. A specific defect was found: the screen blanks during unannotated Dad follow-up lines (notably around 37–39s and 45–46s).
- Fixed the defect in code on this branch: last case-study screen is carried forward over unannotated dialogue, with held screens rendered without replaying their entrance. Commits: `ff844d1`, `1fb59db`, `598ca85`. Regression tests cover the seven authored stages and persistence.
- Validation for head `598ca85be248f1321035947d8d490dd44e3c4edd`: visual-engine CI run [#49377501662](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49377501662) and isolated render preview run [#49377501617](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49377501617) were pending/queued at handoff. Confirm final conclusions and inspect the new artifact before claiming the fix works.
- The isolated preview workflow is read-only and artifact-only: no publishing secrets, no public upload/post, no state-commit step. Its Python dry-run writes only to the ephemeral runner checkout; no persistent state is committed.
- Motion Canvas remains a separate prototype, not validated by the Python preview render; it is not yet narration/audio/caption synchronized. Do not conflate the two outputs.
- Next: inspect the new preview artifact, verify the former blank gaps are gone, then add a subtle evidence-selection cue and more purposeful screen transitions if the result warrants it. Keep the case-study treatment; do not revert to dense architecture diagrams. Tokenization remains deferred until RAG passes.
- No merge, publish, schedule, production-state mutation, secrets/settings change, or paid model call was made.

See [`docs/RENDER_QA_2026-12-15.md`](docs/RENDER_QA_2026-12-15.md) for the full run/artifact details, timeline review, defects and fix evidence.

---

## Latest render review — 2026-12-15

Reviewed [run #49366998254](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49366998254), branch `feature/visual-storytelling-engine`, commit `860723adb09f23d086f14ea7ece1f9978e71239a`.

- The selected script was `scripts/what-is-rag.txt`; the documented case-study acceptance script is `scripts/what-is-rag-evidence.txt`.
- Main Python output: 1080×1920, 24 fps, 89.728 sec with audio. Timeline review at 3-second intervals found board text too small for phone viewing, long repeated/static board holds, and crossing connectors from about 0:54 through the later answer scenes. **Output rejected; visual acceptance remains open.**
- Motion Canvas sidecar: 1080×1920, 30 fps, 16.533 sec, no audio. The seven-card travel-policy example is clearer and more legible, but is a hard-coded silent pilot; it does not consume the selected script or narration timing. **Prototype only; not a replacement for the main output.**
- Next gate: render the main pipeline with `scripts/what-is-rag-evidence.txt` in dry-run mode and review its output. Then make the card-based visual treatment script-aware and synchronized to generated narration/captions before considering production integration.

## Latest implementation status — 2026-12-15

**Implementation:** [bb44486](https://github.com/ambujkhanna/youtube-studio-automation/commit/bb44486cbb45f6bb5d3c6c4b55fb79145ec2621b).

- Added an opt-in Python hook and GitHub Actions checkbox to export a separate Motion Canvas pilot artifact. It is accepted only with the render-only dry-run action; ordinary Python output remains unchanged.
- Cloud render verified: 1080×1920, 30 fps, 16.534 sec, 496 frames. Reviewed one full-resolution sample from each of the seven stages.
- Fixed editor startup dependency, invalid transparent color, invisible mapped stage nodes, overlapping multi-line copy, and a clipped stage label.
- **Still not production-ready:** the pilot is silent and not synchronized to narration/captions. Run the workflow dry-run with `motion_canvas_preview=true`, compare both artifacts at phone size, then decide whether to build full timing/audio integration. No merge or publishing.

---

## Owner direction update — 2026-12-13

The owner rejected the latest RAG output as non-presentable and asked to stop spending effort on complex diagram explanations. This supersedes the diagram-first priorities below for the RAG pilot.

**Pilot treatment:** an evidence-led case study shown as consistent, phone-readable app screens: source document → viewer question → search query → selected passage → model context → cited answer → retrieval failure caveat. No architecture diagram. Keep the example clearly hypothetical and the spoken facts accurate.

**Next gate:** render `scripts/what-is-rag-evidence.txt` in render-only mode and inspect the complete video at phone size. Fix visible issues before generalizing. Do not merge or publish.

---

## Authoritative correction — 2026-12-13

**Do not treat PR #35 as ready to merge.** Earlier status entries contain stale/mixed snapshots. The current visual output has not been accepted. First verify run #49129595981 conclusion, checked-out SHA and artifact; then inspect the complete MP4 frame-by-frame at phone size.

### Unresolved checklist (all remain open)
- [ ] Use board whitespace for relevant supporting illustrations/icons/3D-style visuals.
- [ ] Increase board text size and maintain comfortable edge insets.
- [ ] Eliminate clipped, hidden and overlapping text/nodes/connectors.
- [ ] Decompose complex diagrams into connected two-row/staged layouts.
- [ ] Progressively draw connectors, reveal boxes and write/reveal labels.
- [ ] Preserve previous context during continuous horizontal pans.
- [ ] Choose the best visual grammar per topic; keep visuals subordinate to narration.
- [ ] Improve dialogue captions independently of board typography: size, font style/weight, phrase grouping and semantic keyword emphasis.
- [ ] Validate narration, captions, diagram events and camera movement synchronization.
- [ ] Verify technical accuracy of the RAG explanation.
- [ ] Render/review tokenization separately.
- [ ] Inspect an actual 16:9 long-form caption sample for legibility and board collision.
- [ ] Make missing scene/render failures visible to QC.
- [ ] Investigate Kaggle not generating assets for newly created episodes (run #49123290120).
- [ ] Finish professional engineering-depth rubric, sourced-claim checks and detailed-video pilot.

These are acceptance gaps, not all necessarily code defects. Classify each as implemented-but-unvalidated or not implemented only after checking code and output. CI is not visual acceptance. Continue on PR #35 only; no merge/publish/upload without explicit approval.

# Agent Handover — YouTube Studio Automation

## Authoritative handoff update — 2026-12-13 (21:15 IST / 15:45 UTC)

### Live state
- Repository: `ambujkhanna/youtube-studio-automation`.
- Active implementation branch: `feature/visual-storytelling-engine`; consolidated PR: [#35](https://github.com/ambujkhanna/youtube-studio-automation/pull/35), base `main`, open and unmerged.
- Latest render run: [49129595981](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49129595981), currently in progress. GitHub reports branch `feature/visual-storytelling-engine` and head `13a68977d4e0f7a3b178a33d869a493d4206b311`. Await artifact before reviewing. Confirm the run's selected action and artifact in its logs; do not assume successful rendering until complete.
- PR #35 consolidates the visual-storytelling/RAG/tokenization work. Do not create parallel visual-engine branches/PRs; keep #38/#41 as historical source work, not active tracks.

### Product and visual decisions (latest owner feedback)
- AInation is a professional AI/technology engineering knowledge channel; keep explanations technically meaningful, not shallow or diagram-for-diagram's-sake.
- Diagram choice is flexible: architecture, flow, sequence, data-flow, comparison or another visual grammar may be used when it best explains the topic.
- Use unused board space for relevant illustrations/3D objects/icons; enlarge/inset board text so it is readable and not near the border.
- Complex diagrams should be decomposed into connected stages/rows/screens. Animate the construction: draw connectors, reveal boxes and write labels progressively.
- Preserve continuity during horizontal camera movement; earlier diagram elements should not disappear abruptly. Avoid overlaps, clipping and tiny labels.
- Dialogue captions are a separate requirement from board text: improve their font size, font style/weight, phrase timing and semantic keyword emphasis.
- Keep diagram elements subordinate to the explanation/narration. Review at phone/portrait size.
- Chat responses to owner must remain very short and point-by-point unless asked for detail.

### Immediate next actions
1. Wait for run #49129595981; verify render-only action, checked-out SHA, parameters and artifact.
2. Inspect the full MP4 frame-by-frame at phone size; report only concrete issues and time/frame references.
3. Fix on this branch, rerender and repeat. No visual acceptance until owner agrees.
4. After RAG acceptance, independently validate tokenization and a 16:9 caption sample.
5. Keep Kaggle missing-asset investigation in TODO (reference run #49123290120).

### Safety / workflow boundaries
- Do not merge or close PR #35 without explicit approval after visual acceptance.
- Never use a publishing/upload action for a visual test. Do not publish, schedule, mutate production state, or change secrets/OAuth/settings.
- Preserve the feature-branch `custom/state.json` RAG record; do not overwrite it from `main`.
- Preserve owner-directed keep-both conflict resolutions; only alter a specific behavior after inspecting it and confirming the intended change.
- CI is code validation only; a successful workflow is not visual approval.


## 2026-12-13 — Adaptive RAG board layout fix (in validation)

- Reworked `storyboards/rag-architecture.json` into three narration-synced stages (offline indexing, online retrieval, grounded generation), each using a two-row layout instead of one cramped horizontal row.
- Replaced the separate reranking box with an explicitly labelled optional connector path, reducing node density while preserving the optional rerank concept.
- Updated `pipeline/storyboard_runtime.py` with bounded node cards, larger labels/details and connector chips, plus a dedicated top explanation strip so notes no longer cover the diagram.
- Added/updated storyboard layout regression tests. First CI run exposed invalid final-card bounds and a test expectation mismatch; those were corrected. Latest code head: `d219e7d77543fa5c84de7a6874e7b669c44bb577`.
- **Validation status:** all three required workflows passed on code revision `d219e7d77543fa5c84de7a6874e7b669c44bb577`: Visual explanation engine `49129121989`, Automatic visual planner `49129121969`, Growth engine tests `49129121823`. The docs-only commits after that code revision do not change renderer code.
- **Still required:** render-only RAG MP4 from this exact head; inspect the complete timeline/frame sequence at phone resolution. This code change is not visual acceptance.
- Scope remains PR #35 / `feature/visual-storytelling-engine` only. No merge, upload or publishing.

**Last updated:** 2026-12-13
**Last updated:** 2026-12-24T14:36:00+05:30
**Repository:** https://github.com/ambujkhanna/youtube-studio-automation
**Default branch:** `main`
**Active visual branch:** `feature/visual-storytelling-engine` (PR #35)
**Scope:** AInation Studio only. CurioKids is maintained separately in `ambujkhanna/The-CurioKids-Club`.



## 2026-12-13 — Long-form caption override fix

- Corrected the stale string replacements in `pipeline/finish.py` by moving widescreen ASS style changes into the pure helper `long_form_ass_styles()` in `pipeline/caption_layout.py`.
- Long-form Cap style now uses 58px font, outline 3, shadow 2, and margins L=40 / R=800 / V=24; non-Cap styles are unchanged.
- Added regression coverage in `tests/test_caption_layout.py` for these exact fields.
- Commits: `672f7ff` (helper), `1569ff5` (renderer wiring), `bae94cd` (regression test).
- CI and actual 16:9 MP4 inspection remain pending; PR #35 stays open/draft and no publishing/merge action was taken.

## Current authoritative integration status — 2026-12-13

- **Single visual-engine PR:** [#35](https://github.com/ambujkhanna/youtube-studio-automation/pull/35), branch `feature/visual-storytelling-engine`, base `main`. PR is open and draft; do not merge automatically.
- **Current PR head:** `879460749ab93c6059e0d5029091a4223c1af2dd`. All three CI workflows passed on this head, including caption-layout tests. MP4 visual acceptance remains pending.
- **Consolidation:** the work previously developed through PRs #38 and #41 has been integrated into #35's feature branch. Continue visual-engine work on #35 only; do not treat #38/#41 as active parallel implementation tracks.
- **Owner's conflict-resolution instruction:** during conflict resolution the owner explicitly accepted **both the incoming and current versions**. Record this as an intentional keep-both resolution, not as one side being discarded. Do not later “clean up” either side on the assumption that one was accidental. If a specific duplicate or semantic conflict is discovered, inspect the actual code and ask before removing either behavior.
- **Latest CI:** Visual explanation engine checks, Automatic visual planner checks, and Growth engine tests all pass on current head `879460749ab93c6059e0d5029091a4223c1af2dd`. These are code/CI checks, not visual acceptance.
- **RAG direction:** the current design is the narration-driven continuous horizontal canvas: offline indexing, online retrieval and answer generation are adjacent regions; narration cues drive camera pans; revealed nodes/connectors persist in the scene graph. This supersedes the earlier six-static-card and hide-obsolete-node variants as the current acceptance target. Preserve the earlier decisions as history, not as active requirements.
- **State integrity:** preserve the feature-branch `custom/state.json` RAG upload record for owner review. Do not overwrite it with the `main` version.
- **Still pending:** render-only MP4 from the current code, inspect the actual timeline/pan transitions at phone resolution, confirm caption/board interaction and legibility, and obtain owner approval. No visual acceptance can be inferred from green CI.
- **Long-form caption regression:** fixed in `pipeline/caption_layout.py` and `pipeline/finish.py`, with regression coverage in `tests/test_caption_layout.py`; all three current-head CI workflows pass. Actual 16:9 MP4 review is still required.
- **Safe boundaries:** do not merge/close PRs, dispatch publishing workflows, upload, schedule, or change production settings/secrets/OAuth without explicit approval.

This snapshot supersedes older dated branch counts, dependency-chain descriptions and “PR #38/#41 still active” statements elsewhere in the historical log. Older entries remain for chronology and must not be treated as current status.

## Current channel strategy
- Position AInation as a professional AI and technology engineering knowledge channel.
- Primary audience: technology professionals (engineers, architects, technical leads and engineering managers).
- Format: hybrid — Shorts plus detailed technical videos.
- Explain mechanisms, architecture, implementation choices, trade-offs, limitations and production concerns; avoid shallow definition-only coverage.
- Five pillars: AI architecture/system design; AI engineering internals; building AI applications; enterprise AI/security; production AI engineering.
- Preserve English/global reach and ₹0 additional recurring budget unless user explicitly approves a cost.

## Visual and caption requirements
- Conceptual topics: hand-drawn progressive visual storytelling inspired by the user's supplied storyboard.
- Technical topics: formal, professional architecture/sequence/data-flow diagrams with layers, boundaries, branches, stable node order and accurate connectors.
- Layout/topology must be independent of animation state; node order and positions must never change between frames unexpectedly.
- On-screen dialogue captions need expressive typography, selected keyword emphasis and phrase-level timing. This is separate from uploaded YouTube SRT tracks.
- RAG and tokenization are the first acceptance examples. Inspect actual MP4s and obtain user approval before merging PR #35.

## Active branch/PR rules
- Use only `feature/visual-storytelling-engine` for visual/caption engine work; PR #35 is the consolidated integration PR.
- PR #32 and #34 are closed/superseded; do not revive them as parallel tracks.
- PR #25's design is preserved in the unified branch; close/supersede it only after checking the file on branch.
- PR #11/#10 growth/roadmap and PR #23 art discovery are separate workstreams. Audit/rebase them independently; do not mix into visual engine without a dependency.
- Do not delete branches until unique commits and unmerged work are checked.
- Do not merge based on CI alone; rendered MP4 review is mandatory for visual changes.
- Never dispatch publishing/upload workflow as a render test. Do not expose secrets or modify publishing settings without explicit need/approval.

## First next action
Continue from the ordered checklist in `docs/REPOSITORY_AUDIT_AND_PENDING_TASKS_2026-12-09.md`. First translate the professional channel strategy into configuration/playbook, then implement the storyboard data model and kinetic caption renderer as separate layers on the unified branch.

---


## Read this first

This is the portable onboarding guide for a new ChatGPT conversation, another AI agent, or a human contributor. Read these files before changing the project:
1. [OVERALL_OBJECTIVE.md](OVERALL_OBJECTIVE.md) — background, objectives, scope, exclusions, constraints, success criteria.
2. [PLAN.md](PLAN.md) — target architecture, pipeline, phases, quality gates, future scope.
3. [PROGRESS.md](PROGRESS.md) — verified status, blockers, exact next actions.
4. [CONVERSATION.md](CONVERSATION.md) — chronological requirements, decisions, and rationale.
5. [README.md](README.md) — repository overview and operating rules.

The repository is the durable source of truth. The original ChatGPT thread may be unavailable or truncated. Do not require access to it to continue.

## Project in one paragraph

The user is building three separate English-language YouTube channels for a global audience, launched sequentially. Start with Shorts (initial target approximately 30–60 seconds). The user wants a highly automated content studio using skills, agents, and workflows so their main involvement is reviewing and approving work rather than repetitive production. They can spend about 5–7 hours/week and want to avoid additional monthly subscriptions/API spend (₹0/month initially). Channel 1 (AImation Studio) is a broad AI and technology channel covering AI tools, agents, automation, practical demos, and technology; Channel 2 covers mystery, history, and untold stories; Channel 3 is original animated storytelling. Prove a reusable production engine with Channel 1 before scaling.

## Channel strategy

| Order | Working name | Editorial promise |
|---|---|---|
| 1 | AImation Studio | Practical AI/technology explained through experiments, demonstrations, and useful workflows |
| 2 | The Hidden Archive | Interesting history, mysteries, and untold stories with evidence-led narration |
| 3 | StorySprout Studio | Original animated short stories and characters |

These are working names only. Do not treat names, logos, handles, or trademarks as finalized.

## Non-negotiable constraints

- English narration and on-screen text; global audience.
- Shorts-first; do not begin with 5–15 minute videos.
- 5–7 hours/week user time.
- ₹0 additional monthly subscription/API budget initially.
- Prefer free/open-source/local tools; disclose quotas, trials, usage caps, costs, privacy, and limitations.
- Do not incur paid usage or subscribe without explicit approval.
- Review and approve the first pilot before enabling unattended daily publishing; preserve automated quality and rights gates for every run.
- No fabricated facts, sources, statistics, demonstrations, analytics, or completion claims.
- Respect copyright, asset/music licenses, privacy, and platform rules.
- Never commit secrets or credentials.
- Timestamp every Markdown file whenever created or updated.
- Update CONVERSATION.md and PROGRESS.md after every meaningful work session.

## Current state snapshot

The private repository exists at the URL above; default branch is main. GitHub access was verified to have push/admin permissions during documentation setup. README.md and the four core documents were created and read back from GitHub. Detailed portable documentation is being expanded.

**No production code, installed/adapted skills, agents, workflows, rendered Short, upload, OAuth integration, or analytics integration has been implemented/tested yet.** Verify the live repository before editing; this snapshot may become stale.

## Intended production pipeline

`Research → Idea scoring → Script/hook → Fact check → Storyboard → Visuals/narration → Video assembly → QC → Metadata → Human approval → Publish → Analytics`

Suggested content lifecycle:
`IDEA → RESEARCHED → SELECTED → SCRIPT_DRAFT → FACT_CHECKED → STORYBOARDED → ASSETS_READY → RENDERED → QC_PASSED → HUMAN_APPROVED → PUBLISH_READY → PUBLISHED → ANALYZED`

Add failure/rework states. Failed or unapproved content must not reach publishing.

Each Short should have traceable artifacts as appropriate: idea brief, research/source record, script, storyboard, asset provenance, narration, captions, render settings, QC report, metadata, approval status, publication record, and analytics review.

## Candidate skills supplied by the user

Evaluate, do not assume adoption:
- https://github.com/agricidaniel/claude-youtube
- https://github.com/Jakeschincariol/chatgpt-youtube-agent-skill
- https://github.com/ZeroPointRepo/youtube-skills

Inspect each LICENSE, supported runtime, scripts/dependencies, external APIs/MCP servers, credentials, free-tier limits, privacy, and maintenance. A skill for Claude Code/Codex/another Agent Skills runtime is not automatically executable in ordinary ChatGPT chat. Adapt useful patterns only after license and compatibility review.

## Technical direction — hypotheses only

Potential low-cost components include Python for orchestration, FFmpeg for video assembly/QC, local TTS if voice quality and rights are acceptable, and original or properly licensed visuals. YouTube Data API/OAuth is optional future integration, not a prerequisite for the first pilot.

Do not assume ChatGPT subscription includes API access. Do not assume interactive image generation can be invoked by local scripts. Check current prices, quotas, privacy, rights, and terms before adopting hosted services. Windows is the selected development platform; confirm exact version and hardware before selecting a toolchain.

## Development setup references

- [Windows development guide](docs/WINDOWS_DEVELOPMENT.md)
- [AImation Studio channel brief](channels/aimation-studio/README.md)
- [AImation Studio configuration](channels/aimation-studio/channel.config.json)

## Exact next actions

Follow the latest PROGRESS.md. Current intended order:
1. Finish and verify the detailed documentation/handover pack.
2. Add starter channel directories and configuration templates.
3. Inspect the three candidate skill repositories and their licenses/requirements.
4. Confirm Windows version and hardware.
5. Choose the smallest viable local toolchain.
6. Build Channel 1 playbook, idea backlog, and pilot brief.
7. Produce one Short end-to-end and record time, manual steps, cost, and defects.

Do not jump to channels 2/3, dashboards, cloud infrastructure, or paid APIs before the Channel 1 pilot demonstrates a need.

## How to work with the user

- The user has authorized project-level repository changes. Be proactive, but verify before editing.
- Ask only for essential missing information; do not ask the user to repeat documented decisions.
- Work in small, verifiable phases and report what changed versus what remains pending.
- Prefer a working minimal implementation over speculative architecture.
- Never claim a commit, test, render, deployment, upload, or integration succeeded without checking it.
- Explain cost, quotas, privacy, and rights before adopting external tools.
- Keep user-facing status concise while repository documentation remains detailed.

## Documentation maintenance procedure

After each meaningful work session:
1. Fetch the latest versions of relevant Markdown files.
2. Preserve existing content and historical decisions.
3. Append the new dated decision/work summary to CONVERSATION.md.
4. Update PROGRESS.md with verified completed work, current phase, blockers, and next actions.
5. Update PLAN.md or OVERALL_OBJECTIVE.md only when they materially change.
6. Update README.md or this file if onboarding rules change.
7. Add a timezone-aware ISO 8601 timestamp to every modified Markdown file.
8. Commit and read the files back from GitHub to verify.

Do not promise background updates between conversations; updates happen while an agent is actively working in the repository.

## Copy/paste prompt for a new ChatGPT conversation or another agent

> Continue the YouTube Studio Automation project from https://github.com/ambujkhanna/youtube-studio-automation. First read AGENT_HANDOVER.md, OVERALL_OBJECTIVE.md, PLAN.md, PROGRESS.md, and CONVERSATION.md from the repository. Treat the repository as the source of truth and verify its current state before editing. Do not ask me to repeat decisions already documented. Resume from the exact Next actions in PROGRESS.md. Work in small, verifiable phases; do not claim unverified completion. Preserve the ₹0 additional monthly budget, Shorts-first approach, sequential channel launch, English/global audience, and first-pilot review before enabling unattended daily publishing. After meaningful work, update CONVERSATION.md and PROGRESS.md, timestamp every modified Markdown file, and verify the commits.

## Future scope — not initial commitments

Long-form videos, localization, scheduled trend monitoring, dashboards, deeper analytics/experiments, thumbnail testing, multi-platform repurposing, cloud rendering, and richer multi-agent orchestration may be considered only after the Channel 1 workflow is proven and an observed need justifies the added complexity or cost.

## New requirement: daily automated Shorts publishing

**Added:** 2026-10-30T22:28:47.380+05:30 (2026-10-30T16:58:47.380Z)

The user now wants the project to move into implementation and ultimately generate and publish one Short to YouTube every day, including title, description, hashtags, and metadata. This is explicit authorization in principle for recurring publication, but the destination channel must be connected/authorized and the pipeline must pass an end-to-end pilot first.

Do not claim this is already configured. At the time of this note:
- No production renderer has been implemented.
- No daily scheduler has been configured.
- No YouTube publishing OAuth/connector has been authorized or tested.
- No successful upload has been performed.

A scheduled ChatGPT automation by itself is not a persistent video rendering/upload service. The final design needs a persistent execution host, media pipeline, and authorized YouTube upload path. Keep within ₹0 additional monthly budget unless the user approves otherwise. If any QC, fact-check, rights, or upload gate fails, skip public publishing and report the failure.

The user's daily execution time is still unknown; ask for it in IST. Continue from PROGRESS.md and verify every implementation step.


## Latest channel naming decision — 2026-10-30T22:36:37+05:30 (2026-10-30T17:06:37Z)

Channel 1 working name is **AImation Studio**. The existing editorial concept remains practical AI and technology demonstrations, experiments, workflows, and explanations unless the user confirms a narrower AI-animation focus. Verify channel-name/handle availability and trademark considerations before final brand lock.


## Latest confirmed decisions — 2026-10-30T22:37:39+05:30 (2026-10-30T17:07:39Z)

- Channel 1 working name: **AImation Studio** (availability/handle/trademark not checked).
- Development platform: **Windows**. Do not assume exact Windows version or hardware; confirm before selecting GPU-dependent/local-model tooling.
- Initial publishing target: **daily at 7:00 PM IST**, after first-pilot validation and verification of the connected YouTube destination.
- The user wants routine daily publishing to become unattended after the first successful pilot. Preserve automated factual, rights, duplicate, metadata, and technical QC gates; do not publish on failed checks.
- Channel 1 positioning is confirmed as broad AI and technology: AI tools, agents, automation, practical demonstrations, and technology. It is not restricted to AI-generated animation; animation may be used as a visual technique.


## Approved animation quality benchmark and skills status

**Recorded:** 2026-10-31T00:20:51+05:30 (2026-10-30T18:50:51Z)

The user approved the visual quality of the uploaded 10-second 3D CGI classroom reference as the AImation Studio production benchmark. Require genuine moving characters, expressive gestures/facial animation, consistent character designs, natural dialogue, lip-sync, detailed animated environments, purposeful camera/shot changes, and vertical 1080×1920 delivery. Static image sequences, storyboard panels, sprite sheets, and motion-graphics-only videos are not acceptable.

The user previously shared three external skill repositories:
- https://github.com/agricidaniel/claude-youtube
- https://github.com/Jakeschincariol/chatgpt-youtube-agent-skill
- https://github.com/ZeroPointRepo/youtube-skills

Their README/LICENSE files have been inspected; they are GitHub projects, not installed skills in this ChatGPT runtime. Do not claim they are in use. Review compatibility, dependencies, privacy, external API/key needs, and licensing before adapting them into the Windows project. Their detailed status is in CONVERSATION.md.

No genuine video-generation/character-rigging/lip-sync renderer was available in the current ChatGPT session, so the user's requested new reference-matching sample video has not been generated. Do not fake it with still images. Evaluate real render/generation options, preserve ₹0 recurring spend unless approved, and require review of a genuine pilot before public publishing.


## Current AInation continuation — 2026-12-10

Active branch: `feature/aination-storyboard-runtime`, based on the unified visual engine branch. The user approved implementation of the storyboard runtime. Read `docs/AINATION_STORYBOARD_RUNTIME.md` and `docs/AINATION_STORYBOARD_CONTRACT_V0.1.md` first. Current adapter is opt-in and keeps legacy episode scenes as fallback. The RAG sidecar is the integration fixture. Do not merge, publish, dispatch workflows, or change production settings. Next gates: run CI/tests; verify generated timing line mapping; render-only RAG MP4; inspect all frames for continuity and phone readability; then update this handoff and request owner review.


### Storyboard adapter validation status — 2026-12-10

Draft PR #38 is open. First CI: visual-engine checks passed; unit-tests failed due to a top-level Skia import in the validator module. The import was removed and a follow-up regression test was added, but GitHub did not expose a new run for the follow-up commit. Re-run CI before treating the adapter as validated. Cue phrases were checked against the 15 dialogue lines in the RAG script (25/25 match). Next: validate generated timing line IDs; get a fresh unit-test result; run render-only RAG MP4; inspect every frame and phone-size legibility. Do not merge or publish.


### CI and render-path status — 2026-12-10

PR #38 head `9c4df84788f7db187d749993c19d303e1e2657ba`: Growth engine tests passed (33/33 unit tests); Visual explanation engine checks passed. Workflow audit confirms `Dry run (render only, nothing uploaded)` selects `pipeline/daily.py --dry-run`, which exits before YouTube upload/social posting, and the workflow skips the persistent `save_state.py` commit step. The pipeline writes only ephemeral runner state during dry-run. Publishing secrets are present in the job environment, but dry-run code path does not invoke upload/post functions. No workflow was dispatched because the connected GitHub toolset has no workflow-dispatch operation. Next: use a supported GitHub Actions dispatch for the exact dry-run action only, download artifact, inspect every frame and phone-size crops. Never run normal/scheduled/publish-now actions.


### 2026-12-10 — Latest implementation continuation

PR #38 head advanced from 889b8a58edbdd1bd35c96ac014b519601bb7a624. Both CI checks were green on the previous head (33 unit tests and visual-engine validation). Static code review found connector arrowheads hidden under target cards and packet markers persisting at endpoints. Fixed edge anchoring and packet expiry; added regression tests. Recheck CI on the latest head. Workflow dry-run remains unexecuted; no publish-capable action was dispatched. Continue checking storyboard line mapping and workflow isolation before requesting an owner-triggered render.


### CI confirmation — 2026-12-10

- Code commit `b08cd90a420edd8f1b485091a58caa397dcaf850` triggered fresh PR CI: Growth engine tests passed with 35/35 unit tests, including connector-anchor and packet-expiry regressions; Visual explanation engine checks passed.
- Later commits only update documentation and PR metadata; the tested runtime code is unchanged. Latest branch head is `5f72b575d5a2a539020f651c17ddbc5b986e27a3`.
- PR #38 description refreshed with the exact validation and dry-run safety caveats. PR remains draft and based on `feature/visual-storytelling-engine`.
- Workflow dry-run still has notification side effects on failure/self-check, even though the normal YouTube upload/social-post path is bypassed. A human-triggered dry-run should use only the exact dry-run action and script `scripts/what-is-rag.txt`; do not use scheduled/publish-now/social-backfill actions.
- No workflow dispatch was available through the connected GitHub tools, so the RAG MP4 and full-frame review remain blocked on a supported manual/dispatch path.


## 2026-12-10 — Run #97 storyboard loader fix

Read this before continuing:
- Run #97 (`48467643604`) was confirmed as `Dry run (render only, nothing uploaded)`; workflow job completed and the state commit was skipped.
- The run logs do not contain the expected storyboard-sidecar load message. Root cause is confirmed: `episode_engine.py` runs with `cwd=pipeline/`; the loader used cwd-relative `storyboards/...` paths, so it silently returned `None` and used legacy architecture scenes.
- `pipeline/storyboard_runtime.py` now resolves relative sidecar paths from the repository root (`__file__`), independent of cwd.
- `tests/test_storyboard_runtime.py` adds a regression test that changes to a temporary external working directory.
- Latest test commit: `16b9d42f71398d0fffcc2ab49024a09559e5de6e`. Earlier CI attempts exposed indentation and test-helper mistakes in the regression test; those are corrected in this commit. Fresh CI has not yet been confirmed.
- Next: verify both PR checks pass; then manually request/perform an explicitly render-only workflow run with `scripts/what-is-rag.txt`, verify the `storyboard sidecar: aination-rag-architecture-v1` log appears, and inspect the resulting MP4. Do not trigger the workflow yourself. Do not merge PRs.
- Kinetic on-screen caption styling remains unimplemented. PR #37 is an editorial foundation/documentation/config change and is not a caption renderer. Treat caption styling as a separate follow-on task after the architecture path is proven.


## 2026-12-10 — Regression-test correction

The first two CI runs after the loader fix failed in the newly added regression test (first indentation, then use of a nonexistent `unittest.mock.patch.chdir`). The test now uses `contextlib.chdir` and has corrected indentation in commit `16b9d42f71398d0fffcc2ab49024a09559e5de6e`. The visual-engine workflow passed on the prior head; the corrected unit-test run is not yet confirmed. Do not mark the fix CI-green until that run completes.
\n\n## 2026-12-11 — Latest storyboard runtime handoff\n\n- Branch: `feature/aination-storyboard-runtime`; PR #38 remains draft/open and targets `feature/visual-storytelling-engine`. Do not merge.\n- Prior head `294540e5ca99afe354ecd3f76f7cf6d2b06256d9` had both CI workflows green. Three new commits follow it: `cdee0ae3`, `af3b9c0b`, `2127f979`. CI for these commits is not yet verified.\n- Additional integration defect found and fixed: `episode_engine.py` gated sidecar rendering on legacy scene type `architecture`, while generated RAG episodes do not guarantee that type. A matched sidecar now owns the board rendering for that episode. Numbered episode ID normalization was also corrected and tested.\n- Next: verify latest branch head and both CI checks; then wait for an owner-triggered run selecting exactly `Dry run (render only, nothing uploaded)` with `scripts/what-is-rag.txt`. Confirm `storyboard sidecar: aination-rag-architecture-v1` in logs, download the artifact and perform systematic full-video/frame and phone-size QA.\n- Do not dispatch any workflow, publish, upload, alter secrets/settings, merge, close or retarget PRs. Caption typography is separate and remains unimplemented; do not claim PR #37 delivers kinetic captions.\n\n### 2026-12-11 — Cue timing refinement\n\nThe matched sidecar renderer now starts at its first action cue rather than the episode opening. The ordinary opening title scene is retained before the architecture graph appears. Latest code commits `6e1a3a0e` and `70bc7b7a` need fresh CI. Do not dispatch a workflow; wait for an owner-triggered render-only RAG run.\n\n\n### CI result — 2026-12-11T01:03:00+05:30\n\nThe latest code-bearing commit `70bc7b7a494c2a15d50c9f56a7d6b5d343557ce2` passed Growth engine tests (37/37; job `149440538611`) and Visual explanation engine checks (run `48627063568`). Documentation-only commits followed. Latest branch head after handoff updates: verify before further work. No render artifact exists for this corrected code path.\n

## 2026-12-11 — Visual remediation handoff

- Active branch: feature/aination-storyboard-runtime; PR #38 remains draft/open and based on feature/visual-storytelling-engine. Do not merge.
- Fixed a confirmed lane-title positioning bug: lane labels were passed an x-coordinate 12 px from the left edge to a centered text helper, which placed long titles partly outside the board. They are now centered within each lane.
- Rebalanced the RAG sidecar's node positions and added tests for lane containment and same-lane node overlap. Connector labels are shortened and constrained to small chips; node label/detail typography is reduced to fit the mobile board.
- Added pipeline/caption_layout.py for width-aware caption grouping, two-line wrapping and font-size reduction for long tokens. Updated pipeline/finish.py to preserve natural casing, emphasize selected technical terms with bold/italic styling, and retain speaker-specific active-word color.
- Added tests/test_caption_layout.py; extended tests/test_storyboard_runtime.py.
- Latest code commit at the time of writing: e8d38c440266b00e5bbc990a834723538b29fe56. The GitHub connector had not yet exposed CI check runs for this final head. Verify both PR workflows before calling the changes validated.
- Next: wait for/inspect CI; correct failures; then obtain an owner-triggered run using only Dry run (render only, nothing uploaded) and scripts/what-is-rag.txt. Confirm the sidecar marker, download the artifact, and inspect the complete video and phone-size crops. No publish-capable action.
- No workflow was dispatched, no public upload/post occurred, no secrets/settings were changed, and no PR was merged.

_Last updated: 2026-12-11T17:12:00+05:30_

### CI confirmation — 2026-12-11

- Latest tested head: 5c34df79ba23d8475b8cb77ed380460d5f3f8699.
- Growth engine tests passed: run 48775365142, job 149949745203.
- Visual explanation engine checks passed: run 48775365301, job 149949746097. This run checked Python syntax, the existing architecture renderer contract, the storyboard/caption layout tests and all episode JSON files.
- CI path filters now include storyboard runtime, storyboard JSON, caption layout and finish renderer changes.
- Do not mark visual acceptance complete yet. There is no MP4 rendered from this fixed head. The next required action is an owner-triggered render-only RAG run, then actual phone-size video review. Keep PR #38 draft and do not merge.

_Last updated: 2026-12-11T17:20:00+05:30_

## 2026-12-11 — Second visual review and fixes

- Reviewed run 48780142671 artifact `daily-short-102` (1080x1920, 24 fps, 89.73 sec, 2,153 frames) against the previous render. Inspection used a 0.5-second timeline extraction plus focused frame inspection; do not describe this as a literal human inspection of all 2,153 frames.
- Root cause of blank board: `storyboard_runtime.build()` delayed its element start to the first action cue, L04 “documents”. It now starts after the authored opening title and displays a Retrieve → Generate overview until the first diagram node is revealed.
- Widened RAG nodes within lane bounds and increased lane, node, detail and connector typography.
- Caption output is uppercase and larger, wraps into two lines, uses bold text, a thick dark outline and consistent yellow active-word highlight; technical terms keep bold/italic emphasis.
- Latest code head: `a9302531c3cd0e9df8b432e79956244db1720269`. CI passed: Visual explanation engine run 48785600053/job 149985012962; Growth engine tests run 48785599939/job 149985012503.
- Mandatory next step: owner-triggered render-only RAG run from this exact head; inspect the MP4 for intro board visibility, diagram label readability, caption overflow and character overlap. Do not merge until this fresh MP4 is accepted. PR #38 remains draft/open.

_Last updated: 2026-12-11T18:11:00+05:30_


## Latest continuation — 2026-12-11: RAG visual redesign

- Active PR #38: `feature/aination-storyboard-runtime` into `feature/visual-storytelling-engine`. Keep draft/open; do not merge.
- The user's run #48780142671 rendered old commit `589a4c21b983bf1a1ecb708a58caba4156cd85f6`. Its blank board/caption treatment is not a test of the later intro/caption code. The artifact was inspected directly.
- Latest implementation replaces the dense persistent RAG map with six cue-driven visual stages: overview, offline indexing, online retrieval, context assembly, answer generation, and limitations/trade-offs. Each stage uses 2–4 large cards, explanatory subheading, directional arrows and a stage counter. The stage renderer has a first-stage fallback and emits a `storyboard visual stages: 6` log marker.
- Caption renderer now uses large uppercase bold type, max three words per caption group, two lines, narrower width, thick dark outline, yellow active-word highlighting and technical-term bold/italic emphasis.
- Latest tested head: `b9b2e6d7c49e98dcad6a8d3821b6efc435fc264b`.
- CI passed: Visual explanation engine run 48846945519 (3 architecture, 14 storyboard, 4 caption tests, syntax and all episode validation); Growth engine run 48846945462 (45 tests).
- **Next mandatory step:** user-triggered render-only RAG run from this exact head. Verify sidecar and six-stage log markers, download artifact, inspect full timeline and phone-size frames. CI is not visual acceptance. Do not dispatch publish-capable workflows, merge, or publish.
- No workflow dispatch, public upload, or merge was performed in this session.

_Last updated: 2026-12-11T18:31:00+05:30_


### Latest code validation — 2026-12-11

- Added edge-anchored connectors between staged cards; regression test confirms arrow endpoints stop at card edges.
- Latest tested code head: `657cf94d9d1c731d144f54323e073d60cf5202fd`.
- Visual explanation engine PASS: run 48847198450 (3 architecture tests, 15 storyboard tests, 4 caption tests, Python syntax and all-episode validation).
- Growth engine PASS: run 48847198463 (46 unit tests).
- Documentation-only commits followed the tested head. The sole outstanding gate is a fresh render-only RAG MP4 from the latest branch code, followed by actual phone-size visual review.

_Last updated: 2026-12-11T18:33:00+05:30_

## HANDOFF — 2026-12-12: RAG render acceptance

- Repository: `ambujkhanna/youtube-studio-automation`; active PR #38; branch `feature/aination-storyboard-runtime` → `feature/visual-storytelling-engine`. Keep draft/open; never merge without owner's explicit approval and visual acceptance.
- Owner's run: [Actions #48848866395](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/48848866395).
- Verified run metadata: branch `feature/aination-storyboard-runtime`, SHA `bb9b494d51f1a4beec411a0c9233e89d124886dc`, exact PR #38 head match at time checked; event `workflow_dispatch`.
- The implementation under test is the six-stage RAG storyboard plus responsive kinetic captions. Code was last CI-tested at `657cf94d9d1c731d144f54323e073d60cf5202fd`; later commits through run SHA are documentation-only.
- **Input caveat:** actual `workflow_dispatch` input values were not exposed by the available run metadata/log response. Do not claim action/script parameters verified until log/input evidence confirms render-only dry run and `scripts/what-is-rag.txt`.
- A one-time automated review was scheduled for 40 minutes after the owner's request. At review time: re-fetch run metadata/jobs/logs/artifacts; confirm branch/SHA/inputs; retrieve MP4; inspect timeline and frame samples/contact sheets, focusing on six stages, blank board, connectors, label clipping, caption design and mobile-safe margins.
- If artifact not ready or inaccessible, report that; do not infer visual success from CI. If defects are found, record timestamp/frame evidence and fix narrowly with tests. Update `PROGRESS.md`, `PLAN.md`, `docs/TODO.md`, `CONVERSATION.md`, this handoff and the repository audit.
- Do not dispatch another workflow, publish, upload, change credentials/secrets, or merge without owner authorization.

_Last updated: 2026-12-12T16:00:00+05:30_


## 2026-12-12 — Render #48848866395 completed and visually reviewed

- Run completed SUCCESS (job `render-and-upload`); branch `feature/aination-storyboard-runtime`; exact SHA `bb9b494d51f1a4beec411a0c9233e89d124886dc`. Checkout log confirms the same SHA and branch.
- Dispatch inputs confirmed in logs: `ACTION=Dry run (render only, nothing uploaded)`; `SCRIPT_IN=scripts/what-is-rag.txt`; episode empty. Renderer logged sidecar `aination-rag-architecture-v1` and `storyboard visual stages: 6 | first: overview | last: tradeoffs`.
- Render/QC passed; log explicitly says `Rendered + QC passed (not uploaded)`. No public upload occurred.
- Downloaded artifact `daily-short-103` (artifact ID `16558233087`, 27,720,325-byte ZIP; expires 2026-12-25 18:50:28 UTC). MP4: 1080x1920, 24 fps, 89.728 sec, 2,153 video frames.
- Visual review: generated 1-fps contact sheets spanning the full 89.7-second timeline (about 90 sampled frames) and inspected full-resolution key frames at 0, 4, 8, 42, 52, 68, 74 and 78 seconds. This is systematic timeline sampling plus focused frame inspection, not literal human inspection of all 2,153 frames.
- All six boards are visible in sequence: overview (01/06), offline indexing (02/06), online retrieval (03/06), build context (04/06), answer generation (05/06), limits/trade-offs (06/06). The initial board is blank at the opening animation frame (0s) and has its title/content visible by ~4s; no sustained blank-board gap was observed during the explanation.
- Diagram cards and blue connectors/arrows are visible in inspected frames; stage counter is present. No obvious card overlap, arrowhead occlusion, clipped board labels or caption overflow in inspected samples. Captions use bold uppercase text, dark outline, yellow italic active-word emphasis, generally two-line phrase groups; they remain inside horizontal safe margins in reviewed frames.
- Positive change versus earlier render: staged boards are no longer one dense persistent map; distinct chapters are presented, with legible full-resolution labels. Intro board appears during the opening after its short reveal animation.
- Residual review caveats: one-second sampling cannot rule out single-frame flicker or transient defects between samples; perform frame-by-frame automated image-difference/edge checks if strict exhaustive QC is required. Small board text may still be less comfortable on a small phone than the large captions, though it is readable at native 1080x1920 in inspected frames. No definite blocking visual defect found.
- Recommendation: this render meets the first visual acceptance pass. Keep PR #38 draft/open pending owner playback/approval; do not merge automatically. No code, workflow, publishing configuration or PR state was changed by this review.



## 2026-12-12 — Repository state and dependency refresh

- Re-verified PR #38: open, draft, mergeable; head `9291c1d925211d5c73994932095a409f37ad2438`; base `feature/visual-storytelling-engine` at `4823f624e447516e74306d1337fc1ae290bb4a13`. PR #38 remains 116 commits ahead of its base, with no base-branch drift.
- Re-verified owner render run #103 / Actions run [48848866395](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/48848866395): successful on branch `feature/aination-storyboard-runtime`, render SHA `bb9b494d51f1a4beec411a0c9233e89d124886dc`. Logs explicitly show `ACTION=Dry run (render only, nothing uploaded)`, `SCRIPT_IN=scripts/what-is-rag.txt`, the expected sidecar and six-stage markers, and `Rendered + QC passed (not uploaded)`. Artifact `daily-short-103` is present and unexpired through 2026-12-25 18:50:28 UTC. The commit range from render SHA to current PR head contains documentation-only changes; no runtime code changed after this render.
- Existing visual review is a first acceptance pass based on 1-fps full-timeline sampling plus eight full-resolution key frames, not exhaustive human review of all 2,153 frames. Six stages, connector visibility and caption safe margins looked sound in inspected samples. Residual work: automated all-frame transient/flicker checks and a human owner playback/approval. Small architecture labels remain less comfortable on small phones than the large dialogue captions.
- Refreshed integration dependencies: PR #35 remains draft/open to `main`; its feature branch is 33 commits ahead and 2 commits behind current `main` (diverged from merge base `0709a69b213b52f8d2c6f073184e9997e97979ab`). Do not merge until the two main-only commits and workflow changes are reviewed/reconciled. PR #36 remains 1 commit ahead of the feature base; PR #37 remains 21 commits ahead. Both still target `feature/visual-storytelling-engine`, so they remain dependent on the PR #35 feature foundation. PR #38 is layered on that same feature foundation. Keep this chain explicit; no retarget, rebase, merge or close action was taken.
- CI for the latest runtime code-bearing head `657cf94d9d1c731d144f54323e073d60cf5202fd` is confirmed green: Growth engine run 48847198463 and Visual explanation engine run 48847198450. Three later commits through render SHA `bb9b494d` are documentation-only; 12 later commits through current head are also documentation-only. No code rerun is required solely for these doc commits.
- Next engineering action: add automated frame-by-frame image analysis to the artifact review process (detect unexpected large frame deltas/flicker and out-of-safe-area overlays), without dispatching another render. Then prepare a small, isolated render-workflow hardening proposal: move credential injection behind non-dry-run conditions and suppress failure notifications for explicitly requested dry runs. Do not change workflow behavior or production paths without verifying all callers and tests. No workflow was dispatched in this refresh; no publishing, upload, production-state mutation, merge or PR metadata change was performed.


## Handoff — 2026-12-12 narration-driven RAG redesign

Work is on `feature/aination-narration-driven-visuals`, PR #41 (draft), stacked on `feature/aination-storyboard-runtime` / PR #38. Latest SHA: `ace52e59e10bda004d744d63694bbe90e476913a`.

Implemented: `pipeline/storyboard_runtime.py` now renders cue-timed visual objects instead of the six static stage cards. The RAG sidecar has 53 actions, including reveal/highlight/hide actions. Objects use compact vector illustrations; connector reveals trigger short moving data pulses. `visual_stages` was removed. Tests cover action cues and hide-target validation.

CI: Visual explanation engine run #48928203126 succeeded; Growth engine run #48928203204 succeeded. The prior failed runs were corrected (first by restoring the full validator/helper functions after an overly broad replacement, then by matching the application cue to the exact spoken word `assemble`). Do not treat earlier failed runs as latest status.

Critical pending item: no new MP4 has been rendered for this revision. Trigger a render-only workflow run with `action = Dry run (render only, nothing uploaded)` and `script = scripts/what-is-rag.txt` on this exact branch/SHA. The connected GitHub actions do not expose workflow dispatch, so the repository owner must start that run. Then download the artifact, inspect frames across the entire timeline, report exact timestamps and fix/re-render as needed. Do not claim visual acceptance from CI.


## Resume note — 2026-12-12: continuous horizontal RAG canvas
- Continue on existing PR #41 head branch: feature/aination-narration-driven-visuals. Changes were mirrored from the isolated experiment branch to PR #41 to let its existing CI run; do not create another feature branch.
- RAG storyboard now has one persistent virtual canvas with three horizontal regions (offline indexing, online retrieval, generation). At L08 "query" the camera pans to retrieval; at L12 "language model" it pans to generation. Previously revealed nodes/connectors are never hidden; they move offscreen only due to viewport movement.
- Removed intro cards; opening is a simple heading. Cross-lane/index and original-question connectors use overhead routing to avoid collisions.
- Latest PR #41 code commits: runtime a532427, sidecar 078cdba, tests 14545b4. Read live branch head before continuing because subsequent documentation commits may advance it.
- Structural checks performed: no hide actions; 39 action cues all match dialogue; no same-lane object overlaps; all objects fit lane bounds. These are source-level checks, not execution tests.
- Mandatory next steps: inspect CI on latest PR #41 head, then run a dry-run Daily AInation Short for scripts/what-is-rag.txt on that branch, retrieve MP4 and review full timeline/contact sheets and pan transitions. Do not call it accepted until the MP4 passes.


### CI result — 2026-12-12
- Latest PR #41 tested head: d6a2006dc1c4dbda10f22b8186dc4e171d7efbbc.
- Visual explanation engine checks passed (syntax, architecture contract, storyboard runtime 17 tests, caption layout 4 tests, all 48 episode validations): run 48981992244.
- Growth engine unit tests passed (48 tests): run 48981991990.
- A literal-newline syntax defect in the first test edit was caught and corrected; subsequent CI is green.
- Next required action is a render-only Daily AInation Short using script scripts/what-is-rag.txt on this branch. Use action Dry run (render only, nothing uploaded), board style default, leave episode empty. Do not publish.
- Retrieve the generated MP4 and inspect pan continuity, node/connector persistence, phone readability, narration sync, clipping and transitions before declaring success.


## Chat response preference — YouTube work only
Keep ChatGPT conversation replies short and brief by default. Give only the action/status, important blocker, and the next required step. Do not provide lengthy explanations, implementation detail, or repeated summaries unless the owner explicitly asks for an explanation. This preference applies only to YouTube channel development and improvement conversations; it does not apply to unrelated topics.


## 2026-12-12 — Branch audit: custom episode state integrity
- Audit found `custom/state.json` malformed at the boundary between the RAG episode and `s-trend-2026-12-11-how-does-gpt-works`: the previous episode object was not closed before the next key.
- Fixed the missing `},` on this branch and independently parsed the complete `custom/state.json` successfully. `episodes/state.json` also parses successfully.
- Added `test_channel_episode_state_files_are_valid_json` to `tests/test_storyboard_runtime.py` so both state files are checked by the visual-engine test suite.
- The new test commit is `f191bc1935d8af1b650ae0ff4e2dd99eda514f9f`; no Actions run or commit status is visible for this head yet. Treat CI as pending, not passed.
- PR #41 remains open/draft and 36 commits ahead / 1 behind PR #38. Rebase/integration and rendered-output validation remain pending. No merge or publishing action was taken.
---

## Current handoff — 2026-12-09 (Asia/Kolkata)

**Active implementation branch:** `feature/aination-editorial-foundation`  
**Base:** `feature/visual-storytelling-engine` (PR #35; draft; not approved to merge)  
**Documentation PRs:** #36 (AInation plan, based on the visual integration branch) and #37 (CurioKids plan in its own repository). Neither should be assumed merged.

### What changed in this step
- `channels/aination-studio/channel.config.json`: updated the reference-only editorial positioning, audience, hybrid format, five pillars and technical quality requirements. Preserved publishing and operational settings.
- `docs/AINATION_EDITORIAL_PLAYBOOK.md`: new professional AI/technology editorial playbook.
- No renderer or workflow code changed. No MP4 rendered or inspected. No state/secrets/OAuth/upload settings changed.

### Resume instructions
1. Read `docs/AINATION_EDITORIAL_PLAYBOOK.md`, `docs/REPOSITORY_AUDIT_AND_PENDING_TASKS_2026-12-09.md`, `docs/TECHNICAL_ARCHITECTURE_VISUALS.md` and `docs/TRANSCRIPT_STYLING_PLAN.md`.
2. Review current RAG source script `scripts/what-is-rag.txt`; it is an initial draft and must be fact-checked and storyboarded before it is treated as production-ready.
3. Audit existing content: 48 numbered Shorts, 8 long-form videos and 20 custom scripts. Produce a categorized inventory; do not mass-rewrite.
4. Design the storyboard schema before expanding `pipeline/scenes.py`. Existing `pipeline/visual_planner.py` remains keyword/regex based; the current architecture renderer is a simple horizontal flow, not the desired persistent multi-lane visual system.
5. Implement one small RAG vertical slice, run tests and a render-only workflow, inspect the MP4 end-to-end, and report concrete frame/timestamp issues. Do not claim visual acceptance until the owner reviews it.
6. Keep PR #35 draft and do not merge to `main` without actual MP4 approval. Keep CurioKids work separate.

### Known operational boundaries
- `channel.config.json` is reference-only and is not consumed by the live pipeline.
- Keep uploads Private; do not dispatch publishing actions as tests.
- Do not change OAuth tokens, secrets, schedules, state files or social destinations.
- No paid APIs or recurring spend without explicit approval.
- CI success is not visual approval.


### Content audit handoff — 2026-12-09

Read `docs/AINATION_CONTENT_INVENTORY_AND_RAG_STORYBOARD_2026-12-09.md` before choosing the next content task. The audit inspected episode JSON ep002–ep048, long L01–L08 and the numbered concept scripts. It did not fact-check every catalogue episode or inspect their rendered MP4s.

**RAG storyboard constraints:** separate offline indexing from online query/retrieval; keep persistent index visible; show application/orchestrator executing retrieval and context assembly; connect query/context to LLM; treat metadata filtering, reranking and source citations as optional/configuration-dependent; never invent similarity scores or vector IDs. Keep stable object positions/topology and progressive narration-synced reveal. Preserve Dad–Teen and AInation studio set.

**Do not proceed to broad renderer refactor yet.** First fact-check/source-map the RAG script, write the storyboard data file/schema and topology tests, then render a single render-only pilot. No upload.


### Storyboard sidecar status — 2026-12-09

- Read `docs/AINATION_STORYBOARD_CONTRACT_V0.1.md` and `storyboards/rag-architecture.json`.
- This is a proposed sidecar format, not live renderer functionality.
- RAG sample action line IDs map to the existing 12 spoken lines as `L01`–`L12`; cue phrases must be checked against the exact source dialogue.
- Before rendering, implement validator checks: unique IDs; all lane/object/connector references resolve; normalized bounds stay inside the canvas/board region; connector endpoints differ; action targets exist and match action type; line IDs/cues resolve; order is deterministic; required RAG lane/index/context/app-boundary invariants hold.
- Then build only an opt-in adapter and one RAG render-only test. Do not refactor all existing scenes or alter default production behaviour.


## Current handoff superseding earlier snapshots — 2026-12-12

**Active visual integration branch:** `feature/visual-storytelling-engine` (PR #35 targets `main`; draft; do not merge to `main` without owner approval after actual MP4 review).

**Completed cleanup:** PR #36 and PR #37 were squash-merged into `feature/visual-storytelling-engine` (commits `9af0f2c` and `55d75ca`). The plan, editorial playbook, content inventory, reference-only channel config, storyboard contract and sample are now preserved on the integration branch. Their PRs are closed. Their head branches remain because branch deletion is not exposed by the connected GitHub operations.

**Remaining visual work:** PR #38 (persistent storyboard runtime) and PR #41 (narration-driven RAG visuals) remain nested implementation work. The reviewed run #107 artifact is a Python render, not a Remotion render; it showed diagram crowding/clipping and insufficient process animation. Do not claim Remotion validation. The dedicated manual Remotion POC workflow is on `experiment/remotion-rag-poc` and only typechecks/renders a 20-second POC; it is not a production renderer integration.

**Next actions:**
1. Review PR #35/#38/#41 dependency graph and current checks; keep one integration track and preserve the current head commits.
2. Fix and validate the RAG layout and narration-driven animation; run the dedicated Remotion POC separately only when its purpose is clear.
3. Inspect actual MP4 artifacts at phone resolution; CI or JSON validation is not visual acceptance.
4. Audit growth/art PRs #10/#11/#23 separately; do not combine them with the visual engine.
5. Do not merge to `main`, publish, change production workflows/settings/secrets/state, or delete branches without explicit owner approval.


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
## 2026-12-12 — PR audit and radar regression fix
- Fixed `pipeline/radar.py::_ok()` to normalize incoming topic text before checking the editorial allow/block lists. This preserves the finance/news exclusions and makes direct callers case-insensitive (including `ChatGPT`).
- Validation: GitHub Actions run `48990840626` passed the full unit-test suite (28 tests) on commit `022ea93564bbdc33ded7bbac3fc958714b00708a`.
- PR #41 (`feature/aination-narration-driven-visuals`) is still open/draft; latest head is `70d6fe5ec0cf9816ffb16d1e25ead8b3105548e6`, including the 2026-12-12 main sync and updates to episode state / transcript-styling TODO. It remains 36 commits ahead and 1 behind PR #38's branch; no CI run is associated with that head SHA yet.
- Current dependency chain: PR #35 is 63 ahead / 0 behind `main`; PR #38 is 121 ahead / 30 behind PR #35; PR #41 is 36 ahead / 1 behind PR #38. PR #11 is 107 ahead / 40 behind `main` and has no fresh CI. PR #23 remains 16 ahead / 0 behind `main` with its previously passing test run.
- All PRs remain open and draft. No PR was merged, no publishing settings or schedules were changed, and no live channel state was modified by this audit.

## Current authoritative handoff — 2026-12-13

- PR #35 is still open/draft into `main`; its head before the latest action-order fix was `6bb8cf7c4f34840a06e4366581e7ef478745d6be`, 234 commits ahead of main and 0 behind. Keep it draft; do not merge.
- PRs #36, #37, #38 and #41 are now merged into the feature branch chain. Those merges happened outside this continuation. PR #38's head branch is no longer the active branch; continue on `feature/visual-storytelling-engine` under PR #35.
- The active RAG implementation is the narration-driven persistent horizontal canvas from PR #41: object/connector reveals, highlights and camera pans. Do not use the earlier six-static-stage design as the acceptance target.
- Run #103 rendered SHA `bb9b494d51f1a4beec411a0c9233e89d124886dc`, before the pan-based redesign. It is not visual acceptance for the current code. The artifact expires 2026-12-25 UTC.
- This continuation found duplicate action order values for L08/L12. Validator, RAG sidecar and regression test were fixed in commits `a9120181`, `06a83f82`, `22a8e6fc`. Verify CI on the new head before proceeding.
- No current-pan MP4 has been reviewed. A new owner-triggered render-only RAG run is required. Inspect the full timeline and pan transitions; do not claim literal every-frame inspection unless actually performed.
- Dry-run workflow is not yet fully isolated: secrets are injected into the render step, workflow permission includes `contents: write`, and failure/self-check/QC notification paths remain. Prepare a separate hardening proposal; do not change publishing paths or dispatch workflows.
- Never merge/close PRs, publish/upload/schedule, change secrets/OAuth/settings/billing, or mutate production state. Preserve AInation separation from CurioKids and the professional technical audience.

_Last updated: 2026-12-13T01:04:46+05:30_

### CI confirmation and state-diff audit — 2026-12-13

- The three code commits for the action-order fix are covered by successful checks on commit `22a8e6fcc7c6febe7f4625f431da3650d2ea3854`: unit-tests run `49017153620` (job `150769864981`), visual-engine validation run `49017153542` (job `150769864753`), and planner checks run `49017153702` (job `150769865384`). All completed successfully. Subsequent commits to this branch are documentation-only; latest PR #35 head is `86d0c4e6af06f2d07af7861e89ab5b1f88e5d8bd`.
- Compared state files on the feature branch with `main`: `episodes/state.json` is identical. `custom/state.json` differs only by the `s-what-is-rag` record, marked uploaded with video ID `PjEXjXRYVq8` on the feature branch; it is absent from main. This reflects a separate scheduled upload/state sync, not an action in this continuation. Preserve it for owner review; do not edit or overwrite state files.
- PR #35 remains open/draft. The feature branch is 234 commits ahead of main and 0 behind as of the last compare before the three code commits; refresh counts before any future integration discussion.

_Last updated: 2026-12-13T01:20:00+05:30_

### Final refresh — 2026-12-13

- PR #35 head is now `bc30e118d278b2fbbb6f0f843f3e88e0fbc70311` (documentation-only commits after the tested code head); PR remains open/draft. Live compare: 243 commits ahead of `main`, 0 behind. This supersedes the earlier 234-ahead estimate recorded above.
- Unit test log for code head `22a8e6fcc7c6febe7f4625f431da3650d2ea3854` confirms 61 tests passed, including the new action-order regression. Visual-engine and planner checks also passed on that exact code head.
- No current continuous-pan MP4 is available for acceptance. Do not merge PR #35 until a fresh render of the current code is reviewed by the owner.

_Last updated: 2026-12-13T01:24:00+05:30_


## 2026-12-13 — RAG visual review
- Latest reviewed artifact: run 49073894484, branch `feature/visual-storytelling-engine`, commit `f07307d9482e90118b96a8daced2289e734147d0`; 89.728s, 1080x1920.
- Review: horizontal pan is improved, but diagram labels/details are tiny, the board has unused space, dialogue captions have a single-font treatment, and the board becomes static during later narration.
- Implemented on branch: larger board typography, narration-synced note strip, larger Poppins captions with differentiated active/technical-word styling, and tests.
- CI passed on `ab9a70433e90dc42382f9e7f2e213e195a4388e7` (planner-checks, unit-tests, validate-visual-engine; runs `49120903869`, `49120903753`, `49120903783`). Fresh render-only MP4 still required to verify phone-size readability and no overlaps. Keep PR #35 open until visual acceptance.


## 2026-12-14 — Current render follow-up

- Verified latest relevant render run #114: `49129595981`, branch `feature/visual-storytelling-engine`, SHA `13a68977d4e0f7a3b178a33d869a493d4206b311`; artifact `daily-short-114` / ID `16682884240`.
- This run used `scripts/what-is-rag.txt`, not the newly requested `scripts/what-is-rag-evidence.txt`. It confirms the persistent RAG sidecar is selected but **does not validate** the newer evidence-led app-screen case-study direction.
- Render pipeline reports 2,069 frames at 24 fps and `Rendered + QC passed (not uploaded)`; state commit skipped. No human frame inspection is claimed because artifact extraction failed in the container runtime.
- The current shared workflow is not least-privilege for previews: job permissions include `contents: write`, and the render step receives YouTube/Meta/alert secrets. Do not dispatch it again for an automated test. Plan a separate workflow with read-only permissions, no publish/alert secrets, no state-save/notify steps and artifact-only output. Leave the production workflow unchanged.
- Next: recover and inspect artifact #114; separately render the evidence-led script once an isolated workflow is available; keep PR #35 draft/unmerged pending owner review. Full details: `docs/RENDER_FOLLOWUP_2026-12-14.md`.



## 2026-12-14 — Isolated preview path and evidence-script contract
- Added `.github/workflows/aination-render-preview.yml`: manual, artifact-only preview with `contents: read` / `actions: read`, a constrained `scripts/*.txt` input, no YouTube/Meta/alert secrets, no state-save step and no publish action. It defaults to `scripts/what-is-rag-evidence.txt` and uses the existing free Kokoro renderer. **Not dispatched in this run**; first execution must be reviewed as a preview-only workflow.
- Added `tests/test_rag_evidence_script.py` to assert conversion of the evidence script into all seven expected, cue-matched case-study screens (document, question, search, evidence, context, answer, caveat). CI status is pending until GitHub reports checks for the new test commit.
- The renderer already registers a `case_study` scene builder in `pipeline/scenes.py`; the script converter emits `board.type=case_study` with the authored stage and spoken cue. This establishes a code path, not visual quality.
- No current evidence-script MP4 exists. Keep the feature PR draft and do not claim acceptance before artifact inspection and owner review.


### Isolated preview workflow first-run correction — 2026-12-14
- The first PR-triggered preview run `49156493821` failed before installing dependencies because `inputs.script` is empty for `pull_request` events. Logs explicitly showed `SCRIPT_INPUT:` empty; render was skipped and no artifact was produced. This was a workflow-input bug, not a renderer failure.
- Corrected the workflow to fall back to `scripts/what-is-rag-evidence.txt` when no dispatch input exists, and changed missing-artifact handling to `ignore` so an earlier validation failure is not masked by a second artifact-upload error. Fix commit: `40d269d19e28b6569ac3e28eff7a67b8e42ad731`.
- The three normal PR checks passed on the preceding test commit: planner run `49156438734`, visual-engine run `49156438766`, growth tests run `49156438742`. The evidence-script regression test is included in the visual-engine suite.
- As of this update, no rerun for the workflow fix has been returned by the commit-run query. Do not assume the evidence pilot rendered. Verify the new preview run and artifact before any visual review claim.


## 2026-12-14 — Evidence-pilot render exposed and fixed sidecar auto-selection bug
- Isolated preview run `49156531867` correctly selected `scripts/what-is-rag-evidence.txt` after the input fallback fix, installed Kokoro, converted the script and synthesized all 11 Dad–Teen lines (72.45s). Rendering then failed at `storyboard_runtime.load_for_episode`: generic `rag-architecture.json` was being considered for every episode, and the loader unconditionally accepted the sidecar identity `what-is-rag`. It attached the architecture cues to the evidence script, raising `a01: cue 'documents' is not in L04`.
- Fixed auto-discovery to scope the generic RAG sidecar only to normalized slug `what-is-rag`; explicit `STORYBOARD`/episode metadata remains an intentional override. Added a regression test proving `s-what-is-rag-evidence` does not load the architecture sidecar. Code/test commits: `a4fe340baa422a1f7986167c36fa303ee24e524a`, `931529821b6997f1e47833808da85841e2267232`.
- The first full-suite run found the new test imported `scenes.py` in a minimal test environment without Skia. Removed that unnecessary import; the test now verifies script conversion only. The latest unit-tests run `49156821320` and visual-engine run `49156821326` passed on the corrected test head `aef8a0875cba7406b3e100a18bc8043081d3db24`; planner checks passed on the preceding code head. This includes the sidecar non-selection regression.
- Updated isolated preview workflow to use the evidence script by default for PR events and to trigger on scoped feature-branch pushes; it remains read-only, secret-free and artifact-only. Latest preview run `49156821343` is queued/pending at this snapshot. No successful evidence MP4 exists yet.
- Prior preview attempt #1 failed on empty PR inputs; attempt #2 failed on the sidecar collision described above. Neither is visual acceptance. Full run evidence: `docs/RENDER_FOLLOWUP_2026-12-14.md`.


## Authoritative cross-workstream audit — 2026-12-14

See [docs/AINATION_CURRENT_STATE_AND_REMAINING_PLAN_2026-12-14.md](docs/AINATION_CURRENT_STATE_AND_REMAINING_PLAN_2026-12-14.md) for the refreshed repository-backed status of PRs #35, #42 and #11, the Motion Canvas/Python preview gap, the 40-episode validation/render gates, branch drift, and the prioritized remaining execution plan. This audit supersedes conflicting older snapshots; preserve older entries as history. The latest observed preview run #49355255527 was still rendering when audited and had no artifact listed yet.


## Latest verified continuation point — 2026-12-15

- Live PR #35 head: `021ec0c8ee73a2c5d7cb2fc90b54693c4f6c6d6c`; open/draft; GitHub currently reports not mergeable. Compare to main: 399 ahead / 4 behind.
- Latest code CI on this head passed: visual engine run #49387245901, planner run #49387245911, growth/unit tests #49387245912.
- Latest isolated RAG evidence render: run [#49387247369](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49387247369), artifact `aination-preview-63` (ID `16807222323`). Exact script `scripts/what-is-rag-evidence.txt`; 1080×1920, 24 fps, 75.989 sec, audio.
- Reviewed 76 one-second timeline samples plus targeted full-resolution crops. The previous blank-screen persistence defect is visually fixed. Context card now contains actual question + selected passage. Dad–Teen continuity and caption emphasis are improved.
- Still open: mid-content SUBSCRIBE overlay intrudes on the teaching board (~31s), static stage changes need a restrained evidence-selection cue, and weighted word-timing fallback occurs on at least two narration lines. This is a coherent introductory practical RAG story, not sufficient proof of channel-wide professional engineering depth.
- Motion Canvas is not included in the latest Python preview; its silent fixed demo remains separate and is not narration/caption synchronized. Do not claim integration.
- Next: fix CTA placement/trigger, add subtle selected-passage highlight without clutter, rerender the same evidence script and review. Then render a deeper technical sample (e.g. hybrid retrieval or coding-agent harness) to assess the actual professional/architect audience goal. Keep PR #35 draft; no merge/publish.
- PR #42 and #11 remain separate draft tracks. Current comparisons: #42 146 ahead / 3 behind main; #11 119 ahead / 3 behind. Inspect drift/conflicts only when integration is being prepared.


## 2026-12-16 — latest verified handoff after artifact 41

- Run #49378139985 / artifact `aination-preview-41` (ID 16802449323) is successful; exact code SHA 02df08a54760e9f8e101eb5d08d306009721fa2c. 1080×1920, 24fps, 75.989s, audio. 76 one-second samples plus targeted full-res frames reviewed.
- Important correction: the 40s MODEL CONTEXT card is still the generic “Question + selected passage” text, not the actual authored question/passage. Do not rely on the earlier #493872 note as evidence for this artifact. Inspect `pipeline/script2episode.py` case-study board mapping and `pipeline/scenes.py` case-study rendering; find where stage.text is replaced by a generic label.
- Persistence works through many follow-up lines but brief blank intervals remain around stage boundaries. Red SUBSCRIBE overlay covers board around 32–38s; subscribe/share prompts enter teaching area around 68–72s. TTS log reports weighted fallback for two lines.
- Next: fix context text propagation + test exact output text; suppress teaching-area CTA graphics in case-study mode; tighten transition holds/cue anchors; run visual-engine/planner/growth tests; isolated preview same script; download and re-review changed artifact. Do not expand tokenization yet.
- Workflow safety confirmed from YAML and job log: contents/actions read-only, no publish secrets or publish steps, ephemeral dry-run state only, artifact allowlist only. Keep PR #35 draft/unmerged and no production mutations.


## 2026-12-16 — User-reported visual regression and illustrated RAG correction

- Owner reviewed the current RAG evidence MP4 and correctly reported that the earlier graphics had disappeared: the board was effectively a white panel with a small document icon and text.
- Reinspection confirms the case-study path in `pipeline/scenes.py` was deliberately text-card based. `VISUAL_MODE: case_study` bypasses the older architecture sidecar/renderer. Earlier QA wording that implied the board was already a strong visual explanation was too generous.
- Replaced the text-only case-study stage treatment with distinct Skia illustrations: policy document, user/speech bubble, indexed collection plus search magnifier, highlighted retrieved passage, question and passage flowing into an LLM block, cited answer, and a broken retrieval path with warning.
- Supporting copy remains, but the diagram now carries the explanation. Dad–Teen characters, room, board frame, brand identity, script and narration are unchanged.
- Code commit: `b92c914813aec9036c6a01367fe2a046fe01adb4`.
- Isolated artifact-only preview run #49840023636 is running on the exact code commit. Render artifact, full-timeline frame review, phone readability and cue/CTA overlap are pending. Do not call the graphics restored until that output is inspected.
- PR #35 remains open/draft/unmerged. No publishing, upload, schedule, production state, settings, secrets, OAuth or billing changes.
- Next: inspect run #49840023636 and its artifact; correct any visual/technical issues; then render representative EP049/EP061/EP070/EP083 before broader acceptance. Keep technical content and analytics PRs separate.


## 2026-12-16 — Mid-roll CTA removed

- Frame review of the owner-supplied MP4 showed the red Subscribe reminder was a deliberately scheduled mid-roll at 42% of the runtime, not a random overlay. Removed that AInation reminder from `pipeline/episode_engine.py`; the final spoken CTA/end card remains the only engagement prompt.
- Commit: `466ebddf49f314ff4263e4ebbcadb322ff9399d9`.
- Preview run #49840023636 started on the preceding visual commit `b92c914`; it does not include this CTA change. A subsequent push-triggered run for `466ebdd` was cancelled before jobs/artifacts were created. Need a fresh isolated render on the latest code head before visual acceptance.


## Handoff — 2026-12-16 RAG visual regression
- User reviewed the prior output and reported the technical graphics had been replaced by simple board text. The uploaded MP4 review confirms the first restored-graphics preview improved this but still failed: diagrams too small, blank board intervals, and mid-video Subscribe pill.
- Current branch commit `f5dc43692f8957083956364e804fe60e414eaf4f` enlarges case-study stage illustrations 1.28x and starts them at dialogue-line start to prevent blank gaps. Renderer file: `pipeline/scenes.py`.
- Isolated preview run `49845047415` is in progress. Check its exact head SHA and artifact, then inspect full timeline (not just CI). Accept only if diagrams are large/readable, no blank board gaps, captions/footer safe, and no CTA over the technical explanation.
- Do not merge PR #35, publish, update production episode state, or change channel settings. If accepted, continue with EP049/EP061/EP070/EP083 representative renders.

## Latest owner feedback and animated RAG visual correction — 2026-12-17

- Owner rejected the text-card-like RAG result and clarified that visual explanations must not be removed. Continue on `feature/visual-storytelling-engine` / PR #35 only.
- Newer graphics commit `b92c914813aec9036c6a01367fe2a046fe01adb4` restored seven distinct vector illustrations. Artifact `aination-preview-71` (run `49840023636`) was downloaded and reviewed at 1 fps across the full 76-second timeline using four contact sheets. It confirms graphics exist, but the diagrams remain relatively static/small and not yet sufficient as an engaging visual explanation. It also predates CTA removal and shows a mid-roll Subscribe overlay; do not use it to judge the current CTA fix.
- CTA removal commit `466ebddf49f314ff4263e4ebbcadb322ff9399d9` is present in the current branch.
- Latest renderer commit `9167291dcc8a363f08c7955cb684ae23ef2e71aa` adds animated query packets, index-layer pulse, evidence-selection sweep, converging question/passage packets, model pulse, cited-answer reveal and retrieval-miss pulse in `pipeline/scenes.py`.
- Exact-head validation is in progress: preview run `49884860554` (run 82); visual-engine CI `49884872331`; planner CI `49884872277` (passed); growth tests `49884872366` (passed). Visual-engine and render were still running at handoff. Fetch the preview artifact after completion, verify its workflow run head SHA is `9167291...`, then review systematically at 1 fps and inspect full-resolution crops. No visual acceptance yet.
- Do not merge PR #35 or publish. Keep RAG acceptance open; do not expand tokenization before this pilot passes.



## Handoff — 2026-12-17

- Active branch remains `feature/visual-storytelling-engine`; PR #35 open/draft/unmerged.
- Latest reviewed render: run #49884860554 / artifact #82, SHA `9167291dcc8a363f08c7955cb684ae23ef2e71aa`. It contains stage illustrations, but they are too small at phone size; context question/passage are tiny and a near-empty transition appears around 18s. See `docs/RENDER_QA_2026-12-15.md` appended section.
- Latest implementation commits: `bd88c6b` (separate actual question/passage cards in context illustration), `6033b5d` (unit tests). These commits have not yet been CI/render validated at handoff.
- Check workflow runs for head `6033b5d9fac5513ed203f42c9a607027659c742b`; review exact-head artifact. Keep tokenization deferred and PR #35 draft. Never use production publishing workflow.


## Latest handoff correction — 2026-12-18

- Branch head: `4c13da69bb8ae5edc719a72a994582a3133984da`; PR #35 remains open/draft/unmerged and mergeable at last read.
- Context-card implementation: `bd88c6b` shows actual question and passage as separate input cards. Pure parsing helper and test-isolation correction: `32157e0`, `e9f7299`, `af3c3a8`, `4c13da6`.
- Old Growth CI #50144232683 failed because test imported Skia-dependent renderer. The test was refactored to import dependency-free `pipeline/case_study.py`; this latest correction has not yet been confirmed by a new Growth CI run.
- Renderer checks passed on preceding code commit (#50144232959), but no fresh MP4 exists for the new context-card layout. Preview attempts #50144131583 and #50144232810 were cancelled due workflow concurrency.
- Next: obtain green Growth tests on exact latest head, then a fresh isolated artifact; inspect context-card line fit, stage scale and transition continuity. Keep tokenization deferred; no merge or publish.


## Latest continuation point — 2026-12-20

- Architecture artifact #107 from run #50369976933 was downloaded and reviewed (117 one-second samples; full-resolution crops). Exact source SHA: `5e2062b736a33a976d105f156fc7c0b62ed3ddea`; artifact ID `17261135063`; 1080×1920, 24 fps, 117.44 sec.
- The sidecar is active and shows offline indexing, online retrieval and generation, but the 1.8-unit viewport pan hides the persistent vector index during retrieval. Generation connectors also enter from off-screen. Not accepted; duration exceeds 60–90 sec target.
- Fix on `feature/visual-storytelling-engine`: commit `2a07ccf` changes viewport width to 3.6, online pan to x=0, generation pan to x=1.8; commit `a493c26` adds a regression test for index/query/retriever co-visibility.
- Next: inspect CI and push-triggered render for the new exact head. Verify shared index is visible during online retrieval, app receives question + selected context, no off-screen connector origins, labels remain phone-readable, and Dad–Teen continuity remains. Then compress to 60–90 sec. Keep PR #35 draft/unmerged, do not touch main, and do not resume tokenization before RAG acceptance.

- CI initially caught one stale assertion expecting old pan positions `[1.8, 3.6]`; the new viewport co-visibility assertion itself passed. Corrected the old assertion to `[0.0, 1.8]` in `db046fc`. Check rerun results on latest head before further edits.

- Script `scripts/what-is-rag.txt` was compressed from 241 to 161 words in `df6fed1` to target 60–90 sec; it preserves all storyboard cue tokens (documents/chunks, embedding/vector/metadata/indexed, query/embedded/retriever/similarity, rerank/context/assemble, language model/generates). Next artifact must verify cue validation, TTS duration, and diagram continuity.

- `f4c8f1d` adds generation viewport regression coverage: question, selected context, application, LLM and answer must all fit in the x=1.8 viewport. Await CI and the new render.

- Latest script shortening exposed missing exact cue `indexed` on L06; restored the phrase in `6143c45`. Next run must verify cue validation and TTS duration; no claim of green CI for that script revision yet.

- L08 cue validation required exact `embedded`, not `embeds`; corrected in `9c92c3b`. Check CI and the queued render for exact script SHA.

- Audited every storyboard cue against the compressed script; only L14 `grounding` was missing. Restored in `08e6771`. Exact-head CI and preview are pending.

- Exact RAG script/cue revision `08e6771`: Visual engine #50528470292, Growth #50528470358 and planner #50528470296 all passed. Preview #50528465273 is queued; geometry-only run #50528052193 remains in progress. No updated MP4 yet.

## Latest handoff — 2026-12-21

- Current branch: `feature/visual-storytelling-engine`; PR #35 remains open/draft/unmerged. Latest code/test head: `fe90db04761c2e788dfabe61eb0d5628fd0bc7b7`.
- Artifact #115 from run #50528465273, artifact ID `17326671898`, source SHA `08e6771707a82195a6f3904c66ffb739fe00541f`. Downloaded and reviewed: 92.417 sec, 1080×1920, 24 fps. 92 one-second samples plus full-resolution crops at 13 key timestamps.
- Positive: shared vector index stays visible during online retrieval; query embedding/retriever and generation question/context/application/LLM/answer geometry are on-screen. The previous #107 off-screen index/connector defect is resolved.
- Not accepted: board mostly label/note until ~20 sec; small node labels/details and subtle packet movement; 92.42 sec slightly exceeds target; Like/Subscribe/Share graphics overlap the final spoken CTA.
- New commits: `38c1eef` shorten dialogue; `d9388ad` add L02 overview objects + index bridge; `59f4dee` enlarge node, label, lane and packet drawing; `fe90db0` test early overview.
- Exact-head CI for `fe90db0`: visual engine #50667566615, Growth #50667566609, planner #50667566647 all passed.
- Render #50667564158 is pending. Inspect its exact SHA and artifact. Verify L02 overview starts promptly, index-to-retriever bridge remains clear, labels/details survive phone-scale reduction, packet motion is visible, runtime <=90 sec, and CTA graphics do not cover technical content.
- Preview workflow is isolated: contents/actions read-only, free Kokoro, `daily.py --dry-run`, artifact-only upload. No publishing or persistent production-state mutation. Do not use daily publishing workflow.
- Keep PR #35 draft/unmerged, do not rebase/merge main, and do not resume tokenization until RAG passes visual acceptance.

## Branch drift refresh — 2026-12-21

Fresh compare: feature branch is 532 commits ahead and 9 behind main (merge base `ef1b32424bbbda066ed9a570f92ed7debf34785c`). All 9 main-only commits are daily/weekly state updates, not renderer changes. State-file reconciliation required before any future integration:
- `custom/state.json`: preserve feature `s-what-is-rag` and main `s-trend-2026-12-18-which-ai-is-the-smartes`.
- `episodes/state.json`: main has EP043–EP048 absent from feature; EP041 and EP042 records differ.
- `long/state.json`: main has L07 and L08 absent from feature.
PRs #36/#37/#38 are merged into the feature branch. PR #35 remains draft/open. No rebase or merge was attempted.

## CTA overlay isolation — 2026-12-21

Artifact #115 showed the animated Like/Subscribe/Share card appearing over the board during the final spoken CTA. The board renderer now explicitly owns its teaching area: `board_owns_teaching_area()` returns true for a persistent storyboard or a case-study board, and `episode_engine.py` suppresses the animated CTA in those modes. The existing bumper outro remains enabled for the final Find-us-online card. Added unit coverage for storyboard, case-study and normal-board cases.

Commits: `3d1ff05` helper/policy, `d5e5ed3` renderer gate, `eedf226` regression test. Exact-head Visual engine, Growth and planner CI are queued (runs `50667842760`, `50667842709`, `50667842703`); isolated render `50667837797` is pending. Previous superseded preview `50667564158` was cancelled by the newer push. Do not count it as visual validation.

- Exact-head CI for `eedf2260cdff545332daa3ad2d2031a57726f062` has now completed successfully: Visual explanation engine #50667842760, Growth engine #50667842709 and automatic visual planner #50667842703. The new CTA ownership test is included in the Growth suite. Render #50667837797 remains pending behind an earlier render; no artifact for the CTA-suppression head is available yet.


## Artifact #122 review — 2026-12-22

- Retrieved private artifact `aination-preview-122` (artifact ID `17382884726`) from render [#50667837797](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/50667837797), generated from exact renderer head `eedf2260cdff545332daa3ad2d2031a57726f062`. The render-only job completed successfully; artifact contains the RAG MP4 and thumbnail. Video is 1080×1920, 24 fps, 82.837 seconds, with audio.
- Inspected one frame per second across the complete 83-second timeline (83 samples), plus full-resolution board crops at 6, 19, 25, 42, 55, 60 and 70 seconds.
- Confirmed improvements: the teaching-area Like/Subscribe/Share overlay is absent; the final branded outro remains. Dad–Teen and the existing studio room/brand are preserved. Runtime is now within the 60–90 second target. The board presents offline source documents → extraction/chunking → document embeddings → persistent vector index, then online question/query embedding → retrieval/selected context, followed by application context assembly → language model → answer/references. The vector index remains visible as the shared bridge while retrieval is explained.
- **Not accepted yet.** The diagram is now present and technically coherent, but still reads primarily as a static icon-and-connector infographic rather than the more expressive graphic storytelling requested. At the one-second timeline scale, packet motion is subtle; the early overview at 6 seconds has large unused white space and several nodes are still small relative to the board. The opening title card occupies the first few seconds before the architecture becomes visible. The diagram is legible in full-resolution crops, but must be strengthened for ordinary phone viewing. This is a visual-quality gap, not a missing-architecture gap.
- CI on the exact renderer head passed: visual engine [#50667842760](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/50667842760), Growth [#50667842709](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/50667842709), planner [#50667842703](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/50667842703). The render workflow uses read-only contents/actions permissions, Kokoro, `daily.py --dry-run`, and uploads only a seven-day review artifact; no publishing or persistent production-state step ran.
- Next implementation should prioritize a more visually explanatory treatment, not more labels: animate document pages splitting into chunks, chunk/vector transformation, vectors visibly entering and remaining in the index, a query packet traversing the same index, retrieved passages converging into the application context, and the answer emerging from the LLM. Increase the size/contrast of the key visual objects and reduce unused board whitespace. Preserve the current architecture semantics, no teaching-area CTA, existing Dad–Teen/studio identity, and 60–90 second duration. Add renderer tests for stage visibility/motion only where deterministic; then rerender and review a new artifact.
- PR #35 remains open/draft/unmerged. No main rebase, publishing, production-state mutation, settings/secret/OAuth/billing change. Tokenization remains deferred until RAG visual acceptance.


## Follow-up implementation — packet visibility (2026-12-22)

- Artifact #122 showed the correct architecture, but its data-transfer animation was too fleeting/subtle to read in a phone feed. Updated `pipeline/storyboard_runtime.py` in `49ee7c6`: packet flight duration increased from 0.85s to 1.2s, with a larger/brighter packet core and glow. This changes only the authored storyboard packet animation; node/connector topology and narration cues are unchanged.
- Updated `tests/test_storyboard_runtime.py` in `3e44943` to cover the 1.2s midpoint/end and expiration boundary. **This new code has not yet run CI or produced a new MP4.** Triggered validation is expected from the feature-branch push; inspect exact-head visual-engine checks before requesting another render. If green, render using the isolated artifact-only workflow and verify packet motion at sub-second intervals, not only one-second stills.


## Packet-motion validation update — 2026-12-22

- The packet-duration change and its boundary regression test were validated by exact-code PR checks on code commit `3e449436fd7ed326f469c965ee80fefe00924519`: visual-engine run [#50883357675](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/50883357675) passed; planner run [#50883357767](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/50883357767) passed; Growth run [#50883358070](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/50883358070) passed. The visual-engine job includes storyboard runtime tests and architecture contract checks.
- Isolated preview run [#50883338160](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/50883338160) (run 123) is still in progress; preview #50883349668 (run 124) is pending behind it. No artifact from the packet-motion change is available yet. Do not claim the longer packet is visually proven until run 123's artifact is inspected.
- Latest documentation-only head is `de0d426206802cb2b3c574c6bc075e5a3c068ad9`; no new publishing or production-state operations were performed.


## Handover — evidence-led preview ready for visual QA (2026-12-24)

- Current workstream is the owner-directed evidence-led RAG case study. The isolated preview workflow completed successfully: [run #51253123227](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51253123227), source `4f609e340ad663e6a92a59647d570b28ab74081b`, artifact `aination-preview-128` / ID `17629776072` (33.36 MB; expires 2026-12-30). Artifact has been downloaded.
- Next critical step: inspect the complete MP4 systematically at phone size, including dialogue/cue synchronization, all seven stage transitions, illustration visibility, caption/footer overlap, pacing and Dad–Teen continuity. Render success is not acceptance.
- PR #35 is still open/draft/unmerged. Feature branch compares 579 ahead / 11 behind `main`; do not rebase/merge while daily state files diverge. No production publishing or state mutation. Keep tokenization deferred.


## Handover refresh — 2026-12-25

1. Continue from `feature/visual-storytelling-engine`; PR #35 head currently `fb3157290369a4efc18eccdf6161e1212f0f1f10`. PR #35 is open/draft/unmerged and GitHub says not mergeable.
2. PRs #36, #37 and #38 are already merged into the feature branch. Do not treat #38 as an open review item.
3. Current live compare is 584 ahead / 232 behind `main`. The branch is diverged substantially; no automatic rebase/merge/force push. First inspect changed state/history and preserve both feature and main state records with owner approval.
4. Preview #128 artifact ID `17629776072` is downloaded; expiry 2026-12-30. It is the evidence-led case-study render. Full visual inspection is still outstanding; render success is not acceptance.
5. The isolated preview workflow was verified from YAML and completed steps: read-only permissions, free Kokoro, `daily.py --dry-run`, private short-lived artifact only; no publish or persistent-state commit.
6. Next gate is systematic MP4 QA at phone size and across the full timeline. If media inspection remains unavailable, record that limitation and do not make speculative visual changes. Keep tokenization deferred.


## Handover refresh — preview #129 reviewed — 2026-12-27

1. Active branch is `feature/visual-storytelling-engine`, head `c8e2cfe898337a2e89d298ac2b3279226c4e69a3`. PR #35 is open/draft and GitHub reports not mergeable. PRs #36/#37/#38 are merged into this branch; PR #38 is not an active draft.
2. Preview [#129](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51839463116) succeeded from code head `9d5a59d84327d1efa47e687df21dc24c26796445`. Artifact ID `17869737787`, `aination-preview-129`, expires 2027-01-01 19:59:41 UTC. It is downloaded and reviewed.
3. QA: 75.989 s, 1080×1920, 24 fps, H.264/AAC stereo. All 76 whole-second timeline samples plus representative full-resolution crops were inspected. Seven evidence stages, Dad–Teen/room/brand continuity, answer/citation and retrieval caveat are present. Context-stage text is now readable; minor notes are caption placement over lower torso/upper legs and tight passage-card/connector spacing. Word-level audio sync was not independently re-transcribed.
4. Workflow safety confirmed from YAML and completed job: read-only permissions, free Kokoro, `daily.py --dry-run`, private artifact upload only. A rendered marker is written to ephemeral `custom/state.json`; it is neither committed nor uploaded. The dry-run returns before YouTube/social upload operations.
5. Live compare: feature branch 604 ahead / 285 behind `main`; main head `0e4bf9cd4523e0e192a694782848122391c2ae58`. Divergence is not safe to reconcile automatically. Do not rebase, merge, force-push or touch state files without owner direction.
6. **Do not mark accepted or merge.** The render is improved and ready for owner review; PR #35 stays draft. Keep tokenization deferred until owner acceptance. No public publishing or production-state change occurred.


## Repository refresh — 2026-12-28

- Rechecked PR #35 and the current branch after the 2026-12-27 visual review. PR #35 is still open, draft and not mergeable; head at audit start was `1d13533e58e85f19925e0c49451ee6e970dc4c29`, base snapshot `ef1b32424bbbda066ed9a570f92ed7debf34785c`.
- Fresh compare against `main`: **609 commits ahead / 296 behind**, status diverged; current main head is `b6cd726931f7c5d144ae82fbcc056260028b7028`. This is newer than the prior 609/285 and 604/285 snapshots. No rebase, merge, force-push, base retarget or state-file reconciliation was attempted.
- PR #36 and #37 are merged; PR #38 is also merged. They are historical contributors to the feature branch, not active dependent drafts.
- Preview #129 remains the latest reviewed render: all seven evidence-led stages and Dad–Teen/AInation continuity are present; context typography is readable. Caption placement over lower torso/upper legs and tight passage-card/connector clearance remain owner-review polish notes. Word-level audio synchronization has not been independently transcribed.
- The render-only workflow was re-read and its #129 job rechecked: `contents: read`, `actions: read`, free Kokoro, `daily.py --dry-run`, private artifact upload only. The completed job contains only checkout, script validation, setup, render/QC and artifact upload steps. No publishing step or persistent production-state commit exists.
- No renderer/script input changed, so no new render or repeated CI was started. Keep PR #35 draft, tokenization deferred, and integration blocked on owner review plus deliberate reconciliation of the large branch divergence.


## Repository refresh — 2026-12-29

- Fresh GitHub Actions check confirms preview #129 completed successfully and its private artifact `aination-preview-129` (ID `17869737787`) remains available until 2027-01-01 19:59:41 UTC. No new render was started because renderer/script inputs are unchanged; #129 remains the latest reviewed evidence-led MP4.
- Reconfirmed PR #35 is open/draft/not mergeable. PRs #36, #37 and #38 are merged; no active dependent draft chain remains.
- Fresh compare against `main`: **614 commits ahead / 321 behind**, status diverged. Current main head is `73de7ebd4c39e49bf3bad0bf1178c94bf23919b0`; merge base remains `ef1b32424bbbda066ed9a570f92ed7debf34785c`. Main has continued separate episode/audio/phone-visual QA work through 2026-12-28 (including EP049 and a five-episode validation record). This is distinct from the RAG preview workstream. Do not rebase, merge, force-push, retarget or reconcile state files automatically.
- Re-read the evidence-led script, storyboard loader/validator, episode timing helpers, case-study contract and preview workflow. Case-study boards explicitly bypass episode-wide sidecar loading; the generic RAG architecture sidecar remains identity-scoped to `what-is-rag`; line-cue timing uses the TTS timing table. No concrete new defect was established by this read-only audit. Exact-head CI for the current feature tip is not exposed by the commit-run lookup, so do not infer a new CI pass from the historical runs.
- Preview #129 remains visually improved and owner-review pending: seven stages, cited answer, retrieval-miss caveat and Dad–Teen/studio continuity were confirmed; context text is readable. Caption placement over lower torso/upper legs and tight passage-card/connector clearance remain polish notes. Word-level synchronization has not been independently re-transcribed.
- Render workflow audit remains unchanged: `contents: read`, `actions: read`, free Kokoro, `daily.py --dry-run`, private artifact upload only; no publish or persistent production-state commit step. Keep PR #35 draft and tokenization deferred pending owner acceptance.


## 2026-12-30 — Exact current handoff

- Current branch: feature/visual-storytelling-engine; latest known head 800277f0474959763099d065bc99dd159777a3fe (question-stage cue restored). PR #35 is open/draft/not mergeable. PRs #36/#37/#38 are merged into this branch.
- Live compare: 644 ahead / 356 behind main; main head 6ec487477e9b6f73ac5940150638c9a9c3f512c3, merge base ef1b32424bbbda066ed9a570f92ed7debf34785c. Do not rebase, merge, force-push or reconcile custom/state.json, episode state, or long-form state automatically.
- Preview #132 (run #52585575445, source a5ec332) was downloaded and reviewed. It is 105.301 s, 1080×1920/24 fps, with 100.50 s of TTS lines. All seven evidence-led screens and Dad–Teen/room continuity are present. Board copy is readable; kinetic captions remain over the character torso/leg area. It fails the 60–90 s Short duration gate.
- 16:9 artifact from run #52585575427: Python 101.775 s; Remotion 101.803 s; both 1920×1080/24 fps with audio. Python keeps Dad–Teen but its two-line captions can touch the board's lower border. Remotion uses a polished dark editorial layout but omits Dad–Teen and the established room, so it is comparison-only.
- Script shortened and bounded by tests/test_rag_evidence_script.py (165-word limit). Growth workflow now watches scripts/what-is-rag-evidence.txt on push and PR. Test #492 failed on the old over-budget script; #494 then caught a missing question@deadline stage. Commit 800277f restored that cue. Growth run #495 / [#52596643019](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/52596643019) passed (84 tests).
- Corrected portrait preview #135 [run #52596642889](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/52596642889) is pending behind the earlier preview #133; corrected 16:9 preview #14 [run #52596642954](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/52596642954) is in progress. Check jobs/artifacts, download and review exact-head MP4s before acceptance. Preview #133 was rendered from the shortened script before the question cue was restored and must not be accepted.
- Keep the preview workflow render-only, free Kokoro, daily.py --dry-run, private artifact upload. No publishing/production-state mutation. Tokenization remains deferred until explicit owner acceptance.

## 2026-12-13 11:30 IST — 40-episode technical content batch
- Active content branch: `content/aination-40-technical-episodes`, based on `main`.
- Batch file: `docs/CONTENT_BATCH_2026-12-13.md`.
- 40 new AInation custom scripts: `scripts/tech-01-*.txt` through `scripts/tech-40-*.txt`; existing `scripts/*.txt` format is retained.
- The batch intentionally deepens MCP, agent engineering, RAG and model/inference topics rather than repeating basic AI-use cases. The 40-entry storyboard table defines the visual explanation required for each.
- Trend signals are time-stamped and metric-specific; do not describe them as a definitive global YouTube search ranking.
- Important dependency: rich architecture/process animation is not guaranteed by custom-script picture hints alone. Use the unified visual engine/storyboard runtime (PR #35) and inspect actual render-only MP4s.
- Pending: run parser checks, fact-check, render representative samples, inspect frame quality and obtain owner approval. Never use publishing actions for validation.
- No upload, schedule, production state, live metadata, secrets or channel settings were changed by this content preparation.


## 2026-12-13 — Content batch PR #42 current status
- PR: https://github.com/ambujkhanna/youtube-studio-automation/pull/42 (open, draft, mergeable/clean at last check).
- Branch: `content/aination-40-technical-episodes`; latest recorded head at this handoff: `1f515cb4f8b2a9f047a0deb1608c1f30d6f75fa2`; 28 commits ahead and 0 behind `main`.
- 40 custom scripts and `docs/CONTENT_BATCH_2026-12-13.md` are present. All 40 `TITLE_BOARD` headers use the parser-supported `->` syntax.
- Static format checks passed for all 40: 12–14 lines, 153–180 spoken words, 3–4 picture hints, title ≤70 characters, dialogue line ≤230 characters.
- Actual Python parser execution is still pending. No CI check runs are currently attached to the PR head.
- Do not merge or publish until actual parser validation, per-script technical review and render-only MP4 inspection are complete.


## Current handoff — 2026-12-13
- User correction: the requested output is complete native episode JSON, not custom `scripts/*.txt` files. The daily scheduler discovers `episodes/<folder>/episode.json`.
- Draft PR #42: https://github.com/ambujkhanna/youtube-studio-automation/pull/42
- Branch: `content/aination-40-technical-episodes`; batch files: EP049–EP088 (40 native episodes).
- Existing ready queue EP044–EP048 must be preserved and will be selected first. Do not edit `episodes/state.json`.
- Content is intentionally technical: MCP protocol, agent engineering, advanced RAG, and inference/model architecture.
- Old-topic overlaps were removed or reframed: EP029 agent intro, EP019/023/026 memory/context, EP028 PDF, prior RAG run #107, EP010 automation, EP012 voice assistant.
- Current checks: static schema/cue/icon audit has been run in batches; actual Python validator and rendered MP4 inspection remain required.
- Next: delete `scripts/tech-*.txt` from the PR branch, update PR description, add/confirm CI validation, render four representative samples, inspect frames. Keep PR draft and do not publish.


## Handoff update — CI passed
- All 40 native episodes EP049–EP088 are committed on `content/aination-40-technical-episodes`; no `scripts/tech-*.txt` remain.
- PR CI run 49075195398 passed the real Python validator for all 40 episodes and content gates.
- Existing EP044–EP048 are ready and absent from `episodes/state.json`; they remain the first five scheduler selections after merge. Do not modify state.
- Still required: render-only representative videos and frame-by-frame inspection. PR #42 remains draft; no merge or publish.


## 2026-12-13 — Render run and special-character audit
- User-triggered run [49121323760](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49121323760) checked out PR #42 commit `d4895124b83f20bbff6540a03486359e827d3bb3`.
- Run input was explicitly `Dry run (render only, nothing uploaded)`. It rendered EP050, passed automated video QC, and created artifact `daily-short-111`; no YouTube upload occurred.
- The workflow also saved a `rendered` / `dry run` record for EP050 to `episodes/state.json` in commit `55e2dac5d8dabc75ec0265c28614cfb7b3abd846`. This does not mark EP050 uploaded; scheduler eligibility remains unchanged.
- The render is evidence for EP050 only, not a full-batch render test.
- Parsed all 40 EP049–EP088 JSON files successfully. Existing CI had passed all 40 structural checks.
- Found and corrected a redundant nested `board.board` object in EP053. Replaced em dashes in spoken lines in EP061 and EP079 with ASCII-safe punctuation.
- Hardened `pipeline/validate_episode.py`: spoken dialogue must be ASCII-safe for the English TTS path, and nested board objects now fail validation. Board artwork, emoji and display symbols remain supported separately.
- EP050 logs contain three non-fatal weighted word-timing fallbacks (two MCP/prompt lines and the CTA); rendering and QC still passed. This is an alignment fallback, not a special-character crash.
- Remaining: run the strengthened validator on all 40 via PR CI; render EP049, EP061, EP070 and EP083 in dry-run mode and inspect their actual MP4s. Keep PR #42 draft pending owner review.

## Editorial review follow-up — 2026-12-13
- Corrected EP059's overgeneralised "Yes" about agents always being more flexible.
- Corrected EP077 to explain that dot-product similarity is affected by vector magnitude.
- Corrected EP083 to distinguish the KV cache from PagedAttention's block-based memory management.
- Replaced a repeated explanation in EP084 with a concrete 16-bit versus packed 4-bit storage comparison, including scales/metadata overhead.
- Clarified EP087: speech recognition may stream partial text, while other voice systems process audio tokens/features directly.

## Validator feedback — EP084 cue correction
- Fresh strengthened CI correctly caught stale visual cue words in EP084 after its dialogue rewrite.
- Replaced the stale FP16/INT8/4-bit/memory cue set with narration-matched FP16, 4-bit and storage cues; changed spoken values to "sixteen-bit" and "four-bit" so the cue matcher and TTS receive explicit words.
- Re-run the full 40-episode validator after this correction; do not treat the failed run as a pass.

## State preservation after render-only run — 2026-12-13
- The daily workflow automatically wrote a temporary `ep050: rendered / dry run` record to `episodes/state.json`.
- To keep PR #42 content-only and preserve the production episode queue, restored `episodes/state.json` byte-for-byte to the current `main` version in commit `dd1ca8e8302f68f15b1d26869fd43fced680332f`.
- No EP050 render record or queue/state mutation is intended to merge with this content PR.


## 2026-12-13 — Professional content and board-first rewrite
- Rewrote EP049–EP058 from terminology-led explanations into professional engineering walkthroughs: host/client/server boundaries; tool/resource/prompt operations; MCP initialization and JSON-RPC request correlation; STDIO versus Streamable HTTP operational details; token validation and per-call authorization; model function calling versus MCP versus service APIs; WebMCP action contracts and trust boundaries; A2A task lifecycle; idempotency, retries and stop budgets; supervisor, handoff and parallel orchestration trade-offs.
- Rewrites preserve the native episode JSON schema, Dad–Teen format, exactly 12 dialogue lines and 160–205 spoken words. Board scenes use existing renderer-supported types only.
- Board-first constraint applied: flow diagrams have 2–4 nodes, short labels (maximum 18 characters in the local audit), one clear direction and separate learning points across boards. Narration carries the detail; boards show compact terms and relationships. No unsupported sequence-diagram scene was introduced.
- Corrected EP059's overgeneralised claim that agents are usually more flexible: it now states that flexibility is not automatically better and adds failure paths.
- Audited EP059–EP088: all 30 files retain 12 lines, 3 boards (EP076 has 4), 160–193 words, and flow scenes with 2–4 nodes and short labels. Their existing technical mechanisms/trade-offs were retained; this was a structural/board-fit audit, not a fresh external fact-check of every claim.
- The earlier EP050 render predates this rewrite and is not validation of the new EP050 content. Re-render representative updated episodes before approval.
- Current content branch head at this update: d31fad05a4dc6010155f540179c365158617ea28. PR #42 remains open/draft and unmerged.
- Pending: run fresh PR CI on the new head; render updated EP049/050/051/052 plus representative EP061/070/083; inspect actual MP4s at phone size for clipping, overlap, narration/cue sync and board legibility. Do not infer visual success from JSON or CI.
- No production state, scheduler, publishing workflow, credentials or YouTube visibility was changed.

## 2026-12-13 — Board-first professional episode rewrite: validated
- EP049–EP058 rewritten for experienced AI/software practitioners. The new scripts explain protocol and runtime mechanics, execution boundaries, request lifecycle, operational failure modes, security controls, and architecture trade-offs rather than repeating beginner definitions.
- All ten retain 12 dialogue lines and 160–205 spoken words. They use only renderer-supported scene types; flow boards use 2–4 compact nodes with labels no longer than 18 characters. Complex explanations are split across boards instead of shrinking a full architecture to fit.
- EP059's claim that agents are usually more flexible was corrected to state that flexibility is not automatically better and adds failure paths.
- EP059–EP088 audited: all 30 retain 12 lines, 160–193 words and 3 boards (EP076 has 4); flow boards contain 2–4 nodes and short labels. This is a structural and board-fit audit, not a fresh external fact-check of every technical claim.
- First CI attempt exposed real defects in the rewrite (line count, loop-card cue alignment and one unsupported joined emoji). These were corrected; the failed run is not being counted as a pass.
- Fresh exact-head validation: [run #49128860812](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49128860812) passed all 40 native episode files (40 OK, 0 FAIL). Visual engine checks [#49128860986](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49128860986) and planner checks [#49128860754](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49128860754) also passed on code head 133522b6c1671f6fd8787dc5158756f5f099d653.
- Actual MP4 review remains outstanding. The previous EP050 dry-run artifact predates this rewrite and is not acceptance evidence for the new script. Render updated EP049–EP052 plus representative EP061, EP070 and EP083, then inspect at phone size for legibility, clipping, overlap, animation and narration/cue sync.
- PR #42 remains open and draft. No merge, upload, publishing, scheduler/state, credential or production configuration changes were made.

## 2026-12-13 — Dialogue-first visual alignment (from prior /brutal review)
- Applied the prior MP4 review findings to EP049–EP058: captions/dialogue are the primary learning surface; board callouts and diagrams are supporting context, not the main content. Preserve whitespace, short labels and phone-safe layout; do not keep a dense/static diagram visible after narration moves on.
- Reduced each MCP/A2A episode to exactly 4 board scenes. Most scenes are large single-concept callouts or a two-way comparison; flow diagrams are limited to one per episode and 2–4 short nodes. The scripts retain 12 lines and 160–198 spoken words.
- Fixed a duplicated answer in EP053. Corrected a multiword cue in EP051 after CI exposed that cues must match a single spoken token.
- Initial CI failures were useful: the existing gate enforces 3–4 boards. After correction, exact-head run #49130735128 passed 40/40 episodes; visual-engine checks #49130735134 and planner checks #49130735138 passed.
- Renderer/content boundary: PR #35 (feature/visual-storytelling-engine) remains separate. Its current head is 13a68977d4e0f7a3b178a33d869a493d4206b311, with three CI checks passing. Run #49123511146 produced artifact daily-short-113 from older commit fe340362ed0b22159a24497023d8b4bdc9571825, not the current PR head. Do not use that artifact as proof of current-head visual acceptance.
- The current renderer already builds word-timed captions with active-word highlighting and selected technical-term emphasis. Per-line text_style / highlight metadata remains described as planned in docs/TRANSCRIPT_STYLING_PLAN.md; do not add those fields to episode JSON until the renderer actually consumes them.
- Pending: render updated EP049–EP052 with the current PR #35 renderer and inspect the MP4 at phone size. Then apply the same dialogue-first audit to EP059–EP088. Structural CI is not visual acceptance.
- Communication preference: keep chat updates /compact and point-to-point; retain detailed decisions, checks and handoff in these repository docs.
- PR #42 remains open/draft and unmerged. No publish, scheduler, state, credential or production workflow changes.


## 2026-12-16 — Resume from non-RAG closure sprint

Owner explicitly asked to pause the time-consuming RAG work and close other AInation tasks first. Keep RAG parked; do not continue redesign iterations unless the owner asks to resume.

### Verified current state
- PR #42: open, draft, unmerged; branch `content/aination-40-technical-episodes`; current head at handoff update: `0adb3bcfe0ed7131816dec24263ffb6619b2c724`.
- Batch: 40 native episode JSONs EP049–EP088. Historical CI passed the 40-file validator, but that is not visual acceptance.
- Non-RAG representative sample set: EP049 (MCP host/client/server), EP059 (production-agent reliability), EP061 (coding-agent harness), EP083 (inference serving/batching/KV cache). Defer EP070 because it is explicitly hybrid RAG retrieval.
- Static inspection of EP049/061/083 confirms 12 dialogue turns and renderer-supported board scene types; no MP4 has been generated or visually accepted for this new sample set in this handoff.
- PR #35 remains the renderer integration track and must stay separate from PR #42 content review. PR #11 growth/analytics remains a separate review track.

### Render workflow safety
- `.github/workflows/daily-short.yml` offers `Dry run (render only, nothing uploaded)`, but it also has `contents: write` and an unconditional final `pipeline/save_state.py` step. Do not assume it is state-neutral. Avoid using it for this sprint unless the state side effect is deliberately prevented and verified.
- Prefer the isolated artifact-only preview workflow documented on PR #35 / visual-engine branch.
- Current GitHub connector in this session provides workflow-run/artifact read operations but no workflow-dispatch operation. Do not claim a preview was triggered. If dispatch is performed through an approved route, verify exact branch SHA, episode parameter, dry-run mode, and artifact before review.
- No uploads, publishing, scheduling, merge, or production state changes are authorized by this task.

### Acceptance checklist for each preview
1. Correct episode and exact source commit are recorded.
2. MP4 is playable, expected vertical dimensions/duration, audio present and no render errors.
3. Inspect representative frames across the full timeline at phone size; include each board transition and caption-heavy dialogue.
4. Check board legibility, safe margins, clipping/overlap, caption readability, active-word/keyword emphasis, dialogue-to-board cue alignment and no unexplained blank teaching surface.
5. Confirm Dad–Teen voices, AInation branding and existing visual style are preserved.
6. Record actual defects and evidence; do not infer acceptance from successful CI or a completed workflow.

### Ordered next actions
1. Find and use the isolated artifact-only preview workflow for EP049, EP059, EP061 and EP083. If it cannot accept multiple IDs safely, run one episode at a time.
2. Inspect and record each MP4. Fix only common, evidenced defects; do not broaden scope into RAG redesign.
3. Finish PR #42 content and representative-render review; keep it draft until owner approval.
4. Review PR #11 growth/analytics independently.
5. Reconcile PR #35 branch divergence and review renderer integration only after the content/visual acceptance evidence is available.
6. Resume RAG last, using the preserved preview-78 findings and a finite acceptance checklist.

Keep `PLAN.md`, `PROGRESS.md`, this handoff and the render QA log aligned after every meaningful step.


### Critical correction — preview workflow does not cover native episodes
Inspection of `.github/workflows/aination-render-preview.yml` on `feature/visual-storytelling-engine` shows it accepts only `scripts/*.txt`, renders with subtitles disabled, and checks out the visual-engine branch only. It cannot render PR #42 native episode JSONs or validate captions. Do not dispatch it for EP049/059/061/083 and do not describe it as suitable for this sprint.

The ordinary `.github/workflows/daily-short.yml` supports an episode ID and dry-run, but it grants `contents: write` and unconditionally runs `pipeline/save_state.py`; do not use it as-is for a supposedly isolated review render.

**Required next engineering task:** add a dedicated native-episode preview workflow with explicit content-ref and renderer-ref inputs (or a safely pinned pair), one `epNNN` per run, `--dry-run`, read-only permissions, no secrets or publishing step, no state-save step, captions enabled, and private artifact retention. Then render EP049, EP059, EP061 and EP083 and inspect actual MP4s. Keep this workflow separate from the production daily scheduler.


### Native episode preview workflow added (2026-12-16)
- New workflow: `.github/workflows/aination-native-episode-preview.yml`, implementation commit `d9bd021ce92a1d33aaf9f3f0a2237a7d213b17ee`.
- PR #42 event matrix intends to render EP049, EP059, EP061 and EP083. Manual dispatch accepts one episode ID and explicit content/renderer refs.
- It checks out the renderer and content refs separately, stages only the selected episode, resets state to an empty runner-local JSON, runs `daily.py --dry-run --episode`, and uploads a 7-day artifact.
- Read-only `contents: read`; no secrets, no publish step, no state-save/commit. The dry-run renderer writes only to ephemeral runner state. Captions are enabled.
- Workflow is not yet execution-validated: workflow-run lookup for the workflow commit returned no associated PR run. First confirm PR #42 event actually triggers it and inspect YAML parsing/matrix/checkout SHAs in logs. If no PR run appears, do not push directly to main; pause and get approval for an alternate workflow activation route.
- No sample MP4s have been generated or visually accepted by this workflow yet. Continue to call previews pending until actual artifacts exist.



### EP089 — Anthropic Rattle (2026-12-24)
- Native episode added on PR #42 branch: `episodes/ep089-anthropic-rattle-verified-programming-language/episode.json`.
- Research notes / primary-source references / editorial guardrails: `docs/CONTENT_EP089_ANTHROPIC_RATTLE.md`.
- Static authoring check: valid JSON, 12 Dad–Teen lines, 202 spoken words, 4 boards (title, flow, big, compare). Episode explains function contracts, AnTT proof obligations, MIR/backend verification, the trusted front end, AI-assisted proof motivation, demos, and limitations. Do not describe Rattle as production-ready or claim the whole compiler front end is verified.
- Validation workflow was expanded to 41 episodes (EP049–EP089); PR #42 isolated preview matrix was expanded to include EP089.
- **Pipeline blocker:** no workflow-dispatch action is exposed by the connected GitHub tools. The isolated preview workflow file is absent from `main` (confirmed 404), so do not assume PR synchronize will run it. No validation run, preview MP4, merge, or publish is confirmed. The owner must activate/dispatch an approved workflow path before visual QA.
- Next: run the episode validator for EP089 and the expanded 41-episode gate; activate the isolated preview workflow safely; render EP089 with the pinned renderer/content refs; inspect audio, captions, cue timing and board legibility at phone size; update this handoff with exact run/artifact IDs and findings.



### EP089 CI correction — 2026-12-24
- Initial PR-head checks at `bc9b7794270b7644d79daf0d2adc5c5226f2051e` failed for one exact validator error: `loop cue not in last line` (loop cue was `prove`; final line did not contain that token). Validation run #51510019162 and visual/planner checks #51510019219/#51510019250 all surfaced this same episode-library validation failure.
- Fixed `episodes/ep089-anthropic-rattle-verified-programming-language/episode.json` by changing `loop_card.cue` to `subscribe`, matching the final CTA. Fix commit: `605c160efdf99fc927779f0b7d233013c412dce9`.
- Native preview run #51510019160 was cancelled after branch head advanced; no MP4 artifact exists from it. Workflow lookup for corrected head did not yet show a new run. Do not mark CI or visual QA passed.
- The PR event workflow did execute, correcting the earlier assumption that PR-event execution could not occur just because the workflow is absent on main. The connected tools still expose no explicit workflow-dispatch action. A fresh run for the corrected head is still required.
- Static re-check after fix: 12 lines, 202 words, four boards; final line contains `Subscribe`, matching the loop cue. Continue with a fresh validation + render, then phone-size MP4 inspection.



## 2026-12-24 — Documentation and operational handoff update
- EP089 approved title: **Rattle by Anthropic: Can a Programming Language Prove Its Own Code?** The episode content commit recorded in the project history is `9647451a494e89eb9e0efd43e548ef52ec517953`; PR #42 remains draft and unmerged.
- Run [#51545843584](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51545843584) was triggered on branch `content/aination-40-technical-episodes`, head `9647451a`. At the last observed state, the job was still at Chatterbox setup/cached voices; render, QC and upload had not started.
- Important limitation: the GitHub Actions run API does not expose manually selected `workflow_dispatch` inputs. The connected GitHub tools available here do not provide a cancellation action. Therefore the actual `action` and `episode` inputs for #51545843584 are unknown. Ask the operator to confirm that `action = Dry run (render only, nothing uploaded)` and `episode = ep089`. If not, or if uncertain, cancel the run through GitHub Actions UI before it reaches publishing. Do not claim a dry run, render, QC, artifact or publish outcome without direct evidence.
- EP089 earlier validator failure (`loop_card.cue=prove`) was corrected to `subscribe` in commit `605c160efdf99fc927779f0b7d233013c412dce9`. The run above is associated with commit `9647451a`; inspect the checked-out episode content and final run result before asserting it validates the corrected cue.
- Next actions: verify operator-selected inputs; monitor job steps and logs; if safe dry-run confirmed, inspect artifact MP4 for audio, captions, board timing, phone-size legibility and clipping; then record exact run/artifact IDs and findings. Do not merge PR #42 or publish without explicit approval.
- **Standing documentation rule:** on every documentation edit, update `Last updated` fields with an ISO-8601 timestamp including timezone, and append a dated progress/handoff/conversation entry as appropriate. Always fetch the latest GitHub file and SHA before editing; sequentially use the new SHA after each write to prevent stale-write conflicts.


## Latest handoff — EP089 render review (2026-12-24T14:34:00+05:30)

**Verified run:** [#51545843584](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51545843584), artifact `daily-short-147` / ID `17752928063`. Logs explicitly confirm dry-run action, EP089 selection, render/QC passed, and no YouTube/social upload. MP4: 1080x1920, 24fps, 88.405s. Actual renderer: Python `episode_engine.py` + `finish.py`, not Remotion. Run source commit: `9647451a494e89eb9e0efd43e548ef52ec517953`; state-save commit moved branch head to `fa2a0de97e130e8bdebc1daf581a62b40b8eccbd`.

**Visual QA blockers (do not approve):**
1. Burned-in caption overflow around 8–11s and 47–49s: long hyphenated compiler term extends beyond the horizontal safe area. Root cause: `pipeline/finish.py` groups captions by three words without measuring text width or wrapping (lines 83–102; ASS WrapStyle 2). Implement pixel-width-aware grouping, safe margins, max two lines, font-size fallback, and tests with long words/hyphenated technical vocabulary.
2. Weak topic matching and sparse visuals: only four board scenes are authored in EP089, and the renderer holds a board until the next board scene. Compare board remains through multiple later topics. Abacus icon for precondition is not a good conceptual match; no concrete code/contracts, proof tree, source-to-MIR/backend pipeline, decompressor, ray tracer or specification-failure visual. Add separate topic-specific scenes and meaningful object/data motion for each narration beat.
3. Phone readability/composition: technical board labels are too small relative to the hosts; compare board has excessive unused space. Enlarge and prioritize diagrams, use short labels and code snippets, and make the board occupy more visual attention during technical narration.
4. Word timing: workflow logs report weighted-fallback word timing for three long narration lines; validate caption synchronization after caption reflow.

**State side effect:** workflow step `Commit run state` runs with `if: always()`; dry-run nevertheless saved `episodes/state.json` and commit `fa2a0de`, marking EP089 `rendered` with note `dry run`. Decide whether to gate this state save for dry runs or preserve/document it intentionally.

**Next sequence:** fix caption layout and regression tests; add topic-specific scene coverage and scene transitions; add automated safe-area/overlap/legibility checks; run a fresh render-only job; inspect the complete MP4 at phone size and compare against this artifact. Do not merge PR #42 or publish without explicit owner approval.


## Handoff update — EP089 visual corrections (2026-12-24T15:01:46+05:30)

### Active branch / PR
- Repo: `ambujkhanna/youtube-studio-automation`
- Content/renderer branch: `content/aination-40-technical-episodes`
- PR #42: open, draft; GitHub currently reports mergeable. Do not merge until exact-head checks and a fresh MP4 review pass.
- PR #35: separate shared visual storytelling/RAG initiative; still draft and unmerged. Do not include it in the EP089 merge.

### Code now committed to the PR #42 branch
- `pipeline/caption_layout.py`: conservative width estimation, phrase grouping, semantic line breaks for long technical tokens.
- `pipeline/finish.py`: uses normal spaces so libass can wrap, WrapStyle 0, reduced caption font, 90px horizontal safe margins; long-form and doodle overrides updated.
- `tests/test_caption_layout.py`: regression tests for long technical compounds and caption grouping.
- `pipeline/rattle_scene.py`: purpose-built Rattle scenes (contracts, proof obligations, compiler boundary, decompressor/ray-tracer demos, specification caveat).
- `pipeline/episode_engine.py`: registers the new scene.
- `pipeline/validate_episode.py`: accepts the new scene and checks its secondary `spec_cue`.
- EP089 JSON: 12 dialogue lines / 202 words / 5 board beats. The demos scene transitions to the specification warning at `spec_cue` without adding another dialogue line.
- `docs/ANIMATED_SCENES.md`: describes the new board type.
- CI workflows now compile the changed renderer and run the caption regression test. Native preview uses the same code ref as content ref.

### Verified vs pending
- Verified by repository read-back: all listed files/commits are present; EP089 JSON parses; static audit finds 12 lines, 202 words, 5 boards and no missing cue words.
- Python-level logic check for the caption helper was exercised separately. The current environment does not have Skia installed, so the actual renderer has not been executed here.
- Latest successful GitHub Actions checks are associated with an earlier head, not the new visual fixes. No current-head CI result or MP4 artifact has been verified.
- The connected GitHub actions do not expose workflow_dispatch. Owner must manually run **AInation Native Episode Preview (isolated)**:
  - episode: `ep089`
  - content_ref: `content/aination-40-technical-episodes`
  - renderer_ref: `content/aination-40-technical-episodes`
  - workflow is render/QC-only and has no publishing credentials.
- Review the actual MP4 at 1080×1920 phone size, including caption edges, every board transition, code legibility, trust-boundary labels, the demos→specification cue switch, narration synchronization and the final CTA.

### State / merge safety
- The dry-run EP089 record was removed from the feature-side queue state. `episodes/state.json` now has the same blob SHA as current `main` (`671659a8...`); no production queue advancement is proposed.
- PR #42 description was updated with scope, exact validation gaps and manual preview inputs. Merge only after exact-head CI and MP4 review are successful.
- Do not publish/upload the preview. A green render/QC result is not visual acceptance.


## Handoff addendum — exact-head CI results (2026-12-24T15:03:12+05:30)

- Corrected the literal `\\n` accidentally embedded in `pipeline/finish.py` line 83. Fix commit: `7cf98e7d145b92329046fc72e79668951aee269c`.
- Exact-head checks on that commit are green:
  - Visual explanation engine checks: passed; includes `py_compile`, `tests/test_caption_layout.py`, and all episode validation.
  - Validate AInation Episodes: passed; quality gate for all 41 episodes.
  - Automatic visual planner checks: passed.
  - Growth engine tests: passed; 34 tests.
- Earlier failed visual-engine attempts were on older heads with the literal newline typo. Do not misreport them as failures of the corrected head.
- Preview run `51556399128` is pending; no job or MP4 artifact has been returned yet. The preview should render the corrected branch's renderer and EP089 content from the same ref.
- PR #42 is open/draft and GitHub reports mergeable. Its description has been updated with current CI results.
- Merge remains blocked only by the required actual MP4 review. If the preview remains pending, inspect its queue state in Actions and manually dispatch the isolated preview with episode `ep089`, content_ref and renderer_ref both `content/aination-40-technical-episodes`. No publish/upload step is part of that workflow.


## Preview queue addendum — 2026-12-24T15:04:32+05:30

- Native preview runs were being cancelled while queued because every PR `synchronize` event entered the same concurrency group. Changed the workflow trigger types to `opened`, `reopened`, and `labeled` so routine commits no longer cancel the requested render.
- Added the existing `enhancement` label to PR #42 to request a single controlled preview.
- Current run: [#51556666715](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51556666715), renderer/content revision `a9edce819e8ef6a350349ac317d91eea6b14b1fd`; status is pending, no jobs or artifact yet.
- Older queued previews were cancelled by concurrency and are not acceptance evidence.
- Keep PR #42 draft and do not merge until run #51556666715 starts, completes, and the EP089 MP4 is visually reviewed.


## Handoff — stale preview concurrency lock (2026-12-24T15:05:26+05:30)

- Old native preview [#51556100157](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51556100157) is still running on pre-caption-fix head `bab67628`; its EP089 job remains in the render/QC step. This is not the corrected output.
- Corrected preview [#51556666715](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51556666715) is pending behind the older run because both share the PR #42 concurrency group.
- Workflow PR event types have been changed to `opened, reopened, labeled`, so normal docs commits no longer enqueue another preview and cancel the active/pending one.
- Wait for old run #51556100157 to finish/release the group, then monitor #51556666715. If the old run remains stuck for an extended period, owner can cancel that obsolete run in the Actions UI to release the corrected preview.
- Keep PR #42 draft/unmerged until the corrected EP089 artifact has been reviewed.


## 2026-12-31 — Preview #135 short-form acceptance review

- Reviewed portrait run [#52596642889](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/52596642889), artifact `aination-preview-135` (ID `18176109939`, 32.63 MB; SHA-256 `e91bb2d203e0078b5331003717c9af1870f52b7515345ee78bdacc5c21bfde5e`; expires 2027-01-05 19:43:21 UTC). Source commit: `800277f0474959763099d065bc99dd159777a3fe`.
- MP4 metadata: 74.282 s, 1080×1920, 24 fps, H.264 video + AAC audio. TTS log reports 70.925 s total across 13 Dad–Teen lines (dialogue spans 0.65–69.65 s). Two longer lines use weighted word-timing fallback; line-level cue timing is logged, but independent word-level transcript alignment has not been completed.
- Systematic review: extracted 74 frames at 1 fps across the complete video and inspected full-resolution board/caption crops at 7, 16, 24, 33, 41, 50, 60, 67 and 72 s. The source, question, index/search, selected evidence, question+passage context, grounded answer/citation, and retrieval-miss caveat all appear in sequence. The 30-day answer and Travel Policy §4 citation are highly legible. Dad–Teen and AInation studio continuity are preserved. Captions occupy the lower floor/leg band in sampled frames; they do not cover the teaching board or torso, though lower-leg/foot clearance remains a small polish note.
- This corrected short-form render meets the 60–90 s runtime gate and is the best current portrait candidate. It is ready for owner review, not formally accepted. Do not infer exact-head CI for the later documentation-only PR head from the Growth run alone.
- The 16:9 comparison [#52596642954](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/52596642954) rendered the same 70.925 s dialogue under the long-form 90–900 s QC gate and therefore failed with `duration 70.9s outside 90-900s`. Python MP4 was artifacted; Remotion steps were skipped. This is a format/script-duration mismatch, not evidence against the portrait Short, and is not an accepted 16:9 output. Do not rerun unchanged; a separate 90+ s long-form script is required if widescreen remains in scope.
- Preview workflow safety confirmed from YAML and job log: contents/actions read-only, Kokoro free local model, `daily.py --dry-run`, private artifact upload only, no publish credentials or publishing step. No production state mutation.
- PR #35 remains open/draft; PRs #36/#37/#38 are merged into its feature base. Fresh compare: feature branch is 699 commits ahead and 1 behind `main` (merge base `9b40a195ae4c06a844c27a484dd1aa6d93afe399`; current main `26f4a220897722845f19c6b77f382ac5a3d4cd93`). PR metadata reports mergeable=true, but keep draft and do not merge/rebase/force-push without owner approval. This supersedes the stale 650/356 and 619/321 snapshots.
- Tokenization remains deferred pending owner acceptance. No publishing, merge, rebase, state reconciliation, settings, secrets, OAuth or billing changes.


## 2026-12-31 — Exact-default portrait rerender queued

- Current workflow default is `scripts/what-is-rag-evidence-short.txt` (159 spoken words, 14 dialogue lines; seven cue stages; regression budget <=170 words). Preview #135 reviewed the earlier 165-word evidence script at 74.282 s, so it does not validate this newly selected default.
- Added an explanatory workflow comment to trigger the isolated push-path preview on the current default. Commit `ea86da33e8c7b7389e2ebd30030f16740a699d77`; run [#52822263460](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/52822263460) is in progress. It is checking out the exact feature ref and has passed script-path validation; no artifact yet. Inspect the resulting MP4 before accepting the 159-word short variant.
- The preceding #135 review remains a strong portrait candidate, but owner acceptance is still required. The 16:9 #14 run is invalid for long-form acceptance because its 70.9 s source falls below that workflow's 90 s minimum; a separate longer script is needed if landscape delivery remains required.


## 2026-12-31 — Short-script validation defect and retry

- Exact-default preview [#150](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/52822263460) correctly selected `scripts/what-is-rag-evidence-short.txt` but stopped before TTS/render: the script validator rejected two spoken em dashes (U+2014) in the embedding and context lines. No MP4/artifact was produced. This was a content-validation failure, not a rendering failure.
- Corrected both spoken phrases to ASCII punctuation in commit `1f1f98f8134e8dc355d67d15b10439207cbbfbd4`. Existing `test_short_variant_keeps_seven_stages_within_short_duration_budget` asserts `script2episode.build` returns no problems, so the same parser validation is regression-covered.
- Exact-default rerender [#52822507702](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/52822507702) is in progress on the corrected script. Do not accept until the artifact confirms successful TTS, 60–90 s output, all seven stages, and phone-size readability. The portrait #135 candidate remains separately reviewed but used the prior script.
