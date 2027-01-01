## Evidence-led RAG pilot — execution update (2026-12-23)

- Reconfirmed the owner direction recorded below: use the evidence-led case study, not the architecture diagram. The seven stages are source document, viewer question, search, selected evidence, question+passage context, cited answer, and retrieval-miss caveat.
- Corrected `.github/workflows/aination-render-preview.yml` so manual dispatch and fallback both default to `scripts/what-is-rag-evidence.txt`. The workflow's read-only permissions, free Kokoro, `daily.py --dry-run`, and private artifact-only upload were retained.
- Architecture render #127 is superseded and is not acceptance evidence. The first render under the corrected default is [#128](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51253123227), currently running; its artifact must be reviewed before acceptance.
- PR-head CI after the workflow/docs correction passed: Growth #51253132591, Visual engine #51253132458, planner #51253132473.
- PR #35 remains draft/open/unmerged. No production-state change, public post, merge, or rebase. Tokenization remains deferred.

---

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

**Output status: NOT ACCEPTED. PR #35 must remain open.** This list supersedes stale review-head and CI statements below. Run #49129595981 must be checked for completion, exact SHA and artifact before review.

### Still open — visual acceptance
- [ ] Full frame-by-frame RAG MP4 inspection at phone size.
- [ ] Fill board whitespace with relevant illustrations/icons/3D-style supporting assets.
- [ ] Improve board text size and safe margins.
- [ ] Fix all clipping, hidden labels, collisions and overlaps.
- [ ] Use connected multi-stage/two-row layouts for complex diagrams.
- [ ] Animate progressive drawing/reveal of connectors, boxes and labels.
- [ ] Preserve context across continuous horizontal pans.
- [ ] Select the best visual grammar per topic; avoid diagram-centric storytelling.
- [ ] Improve dialogue caption typography separately from board text, including font size/style/weight, phrase timing and semantic emphasis.
- [ ] Verify narration-to-caption/diagram/pan synchronization and technical accuracy.
- [ ] Render and review tokenization independently.
- [ ] Inspect an actual 16:9 caption sample for readability and board collision.
- [ ] Ensure failed/missing scene visuals are surfaced by QC.
- [ ] Investigate missing Kaggle-generated assets for new episodes (run #49123290120).
- [ ] Complete professional engineering-depth rubric, claim/source checks and detailed-video pilot.

Passing tests only validates covered code paths. It does not close any rendered-output acceptance item. Keep PR #35 unmerged until owner reviews and approves the output.

# AInation Studio — Remaining Work & Acceptance Gaps (Visual Engine)

## Latest validation update — 2026-12-13 (21:15 IST / 15:45 UTC)

- Current render run [49129595981](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49129595981) is **in progress** on `feature/visual-storytelling-engine` at `13a68977d4e0f7a3b178a33d869a493d4206b311`. The branch/head is correct; artifact, run conclusion and actual visual acceptance are pending.
- Owner-approved direction is not limited to architecture diagrams: choose flow, sequence, architecture, data-flow, comparison or another diagram type per explanation. Use board whitespace for supporting illustrations/3D visuals, keep labels readable/inset, progressively draw nodes/connectors/text, and maintain continuity as the camera pans horizontally.
- Dialogue caption typography remains a distinct acceptance item; board-label improvements do not satisfy it. Check font size/style/weight, phrase timing and semantic emphasis in the actual video.
- Frame-review checklist: phone-size readability; useful board-space utilization; no clipped/colliding labels; progressive drawing; persistent context across pans; diagram-to-narration balance; dialogue caption legibility; technical accuracy and narration sync.
- Do not mark complete based on CI. Review full MP4, fix defects, rerender and obtain owner approval before merging PR #35.


## 2026-12-13 — Adaptive RAG board layout fix (in validation)

- Reworked `storyboards/rag-architecture.json` into three narration-synced stages (offline indexing, online retrieval, grounded generation), each using a two-row layout instead of one cramped horizontal row.
- Replaced the separate reranking box with an explicitly labelled optional connector path, reducing node density while preserving the optional rerank concept.
- Updated `pipeline/storyboard_runtime.py` with bounded node cards, larger labels/details and connector chips, plus a dedicated top explanation strip so notes no longer cover the diagram.
- Added/updated storyboard layout regression tests. First CI run exposed invalid final-card bounds and a test expectation mismatch; those were corrected. Latest code head: `d219e7d77543fa5c84de7a6874e7b669c44bb577`.
- **Validation status:** all three required workflows passed on code revision `d219e7d77543fa5c84de7a6874e7b669c44bb577`: Visual explanation engine `49129121989`, Automatic visual planner `49129121969`, Growth engine tests `49129121823`. The docs-only commits after that code revision do not change renderer code.
- **Still required:** render-only RAG MP4 from this exact head; inspect the complete timeline/frame sequence at phone resolution. This code change is not visual acceptance.
- Scope remains PR #35 / `feature/visual-storytelling-engine` only. No merge, upload or publishing.

**Review date:** 2026-12-13  
**Branch:** `feature/visual-storytelling-engine`  
**PR:** [#35](https://github.com/ambujkhanna/youtube-studio-automation/pull/35)  
**Reviewed head:** `53c5ac0a2ffe7102b5925b4d8ea81ebbc79dc6e5` (audit snapshot; subsequent documentation-only commits update this checklist).  
**Branch comparison at review:** 257 commits ahead / 1 behind `main`. PR open, draft, not merged.

## Executive status

The storyboard/runtime prototype is implemented and its CI checks passed. The feature is **not output-accepted**: no current-head render-only RAG or tokenization video has been reviewed and approved. The long-form ASS style override defect has been fixed with regression coverage; CI and rendered-output acceptance remain pending. The requested expressive caption treatment is only partially implemented.

**CI evidence:** visual-engine run `49069774871`, planner run `49069774874`, tests run `49069774870`. These prove tested code paths only, not video quality.

## Implemented

- RAG storyboard sidecar and runtime exist: `storyboards/rag-architecture.json`, `pipeline/storyboard_runtime.py`.
- Stable object/connector IDs, authored positions, connector endpoints, narration cue matching and validation are present.
- Runtime supports reveal/hide/highlight, packet movement, label updates, notes and `pan_view`.
- RAG storyboard covers offline indexing, online retrieval and answer generation with narration-cued pans.
- Sidecar is connected to the renderer as an opt-in path.

## Remaining work

### P0 — Rendered output acceptance

- [ ] Run a **render-only RAG MP4 from this exact branch/head**; explicitly disable upload and publishing.
- [ ] Verify checkout branch, commit SHA, render parameters and artifact/run ID.
- [ ] Review the entire timeline: opening overview, each reveal, both camera pans, connector transitions, ending and narration sync.
- [ ] Check mobile/portrait readability, diagram scale, labels, connector collisions, clipping, safe areas and camera movement.
- [ ] Fix defects, rerender and repeat review until owner approval.
- [ ] Render a separate tokenization example and review it independently.

No current-head RAG or tokenization render is established as visually accepted. A previous Python-renderer sample (`daily-short-107`) was not approved: diagram too small, labels/paths overlapped or clipped, sequence too static and hosts dominated. That was sampled at one-second intervals, not exhaustively frame-by-frame.

### P0 — Confirmed long-form caption bug

- [x] Fix the `LONG` override in `pipeline/finish.py` (2026-12-13).
- [x] Add regression coverage for generated ASS font size, outline/shadow and margins.
- [ ] Render a 16:9 sample and verify caption/teaching-board collision (CI/MP4 review pending).

**Defect:** base style is `Cap,M PLUS U Bold,96`, while the long-form replacement searches for `Cap,M PLUS U SemiBold,70`. The margin replacement also does not match the base values. The replacements therefore do not apply; long-form can retain Shorts styling.

### P1 — Caption treatment is only partial

- [ ] Implement expressive on-screen captions as an overlay system, separate from YouTube SRT tracks.
- [ ] Support optional script/line-level emphasis hints with deterministic fallback.
- [ ] Use deliberate phrase grouping and meaningful semantic emphasis, not only a fixed keyword list.
- [ ] Review font weights/styles, accents, timing and overlap in actual MP4s.
- [ ] Test style hints, fallback, unknown styles, speaker changes, long technical terms, timing boundaries and safe areas.

Current behaviour groups captions into short chunks, highlights the active word and applies bold/italic to a fixed list of technical words. It still uses one main font family/style. Existing layout tests do not prove the requested stylistic range or actual visual quality.

### P1 — Storyboard contract and runtime alignment

- [ ] Decide which additional actions are genuinely needed: progressive stroke drawing, object movement/transformation, comparison, branching and richer annotations.
- [x] Align `docs/AINATION_STORYBOARD_CONTRACT_V0.1.md` with runtime actions: documented `hide_object`, `hide_connector` and `pan_view`, including their effects/payloads (2026-12-13).
- [ ] Make scene/render failures visible as QC failures or actionable warnings.
- [ ] Add regression tests so missing scene frames cannot be silently accepted.

**Risk:** `pipeline/scenes.py` documents that a scene failure may cause the scene to be skipped for that frame while rendering continues. A green render must not conceal missing visuals.

### P1 — Professional technical-channel promise

- [ ] Define and apply a technical-depth rubric: prerequisites, mechanism, architecture/data flow, implementation, trade-offs, failure modes, security/operational limits, sources and practical takeaway.
- [ ] Add claim-to-source mapping and a technical validation checklist.
- [ ] Produce a detailed-video pilot proving the hybrid Shorts + technical long-form format.
- [ ] Enforce agreed content-quality requirements in pipeline checks where practical.
- [ ] Add a per-video synthetic-media disclosure review gate if required.

The channel config documents a professional engineering audience and hybrid format, but per-video synthetic-media review is explicitly not implemented. The RAG sample script explains the basic flow but does not yet demonstrate full engineering depth, sourced claims, concrete implementation/configuration or detailed operational/security analysis.

## Branch sync caution

At review, `main` had one commit absent from this branch; that commit only changes `episodes/state.json`. This branch separately contains the RAG record in `custom/state.json`. Before syncing, inspect and preserve both state histories; do not overwrite one with the other.

## Acceptance gate — do not call this branch complete until

1. Long-form caption override is fixed and regression-tested.
2. Current-head render-only RAG MP4 is produced and reviewed.
3. Tokenization is rendered and reviewed as a second storyboard example.
4. Requested caption treatment is visible and synchronized in actual MP4s.
5. Technical accuracy, continuity, mobile readability and narration sync are accepted.
6. Owner explicitly approves the output.
7. The one-commit `main` update is reconciled without losing either state file's information.

## Safety boundary

No publishing workflow, upload, live channel change or PR merge is authorized by this checklist. Use render-only validation.


## 2026-12-30T23:50:00+05:30 — growth implementation handoff added to the unified AInation PR

- PR #11's analytics/growth implementation is now consolidated into PR #35; the separate PR is closed as superseded. The 16 growth/analytics code and test files were additions to the original #35 change set, not replacements for existing visual-engine code. This document and PROGRESS.md were preserved and updated append-only.
- Implemented in the consolidated branch: standard YouTube Analytics collection, age-matched cohorts, retention curves, country/language reporting, topic-format performance, manual playlist planning, related-video candidates, and a Reach Basic reader. Scheduled analytics is read-only; no Reporting API job creation is performed.
- Remaining growth acceptance: reconcile publication dates/cohort provenance, verify retention coverage and missing-vs-zero handling, confirm Shorts swipe metrics are available or explicitly unavailable, refresh country/language evidence on a suitable window, and owner-review topic/playlist/related-video recommendations.
- Reach Basic is blocked until a valid reporting job exists. Do not create one without explicit owner approval; current workflow reports its absence safely.
- Keep PR #35 open as the only AInation implementation PR until the visual/render and growth evidence gates are complete. No live playlist, metadata, publishing, upload or schedule changes.
