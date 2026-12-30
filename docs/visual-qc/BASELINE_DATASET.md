# Phase 1 — Visual QC baseline dataset: AInation Studio

**Last updated:** 2026-12-24T18:18:13+05:30
**Task:** Phase 1 / Task 1.1 — representative episode sample  
**Status:** Candidate set selected from committed episode manifests; rendered-media acquisition and frame-level baseline inspection are not yet verified.

## Purpose and selection method

This is a fixed, reviewable sample for the upcoming visual-planning and quality-control work. Selection is based on variety of visual storytelling demands represented by the committed native episode manifests, not on performance claims. The sample spans a conversational explainer, a real-world perception/process explanation, protocol architecture, a multi-stage data pipeline, and a timely technical topic.

| Episode | Topic | Baseline archetype | Why it is included | Source manifest |
|---|---|---|---|---|
| EP004 | How Does ChatGPT Actually Work? | Foundational concept / conversational explainer | Tests whether abstract language-model concepts can be communicated with simple visual metaphors and dialogue. | `episodes/ep004-how-chatgpt-works/episode.json` |
| EP035 | How Self-Driving Cars See the Road | Real-world system / perception and process | Tests visual relevance for sensors, objects in a road scene, and a decision pipeline. | `episodes/ep035-how-self-driving-cars-see/episode.json` |
| EP049 | MCP Internals: What Host, Client and Server Actually Do | Technical architecture / component boundaries | Tests multi-component diagrams, relationships, and technical labels. | `episodes/ep049-mcp-host-client-server/episode.json` |
| EP069 | RAG Indexing: How Documents Become Searchable | Data pipeline / sequential process | Tests multi-step flows, technical terms, and information density. | `episodes/ep069-rag-ingestion-indexing-pipeline/episode.json` |
| EP089 | Rattle by Anthropic: Can a Programming Language Prove Its Own Code? | Timely technical topic / code and proof concepts | Tests abstract programming concepts, contracts, proof stages, and a current-topic narrative. | `episodes/ep089-anthropic-rattle-verified-programming-language/episode.json` |

## Coverage notes

- The committed manifests are present on the base branch and identify all five episodes as `ready`.
- The selection intentionally includes both simple and technically dense scenes.
- A person/inventor biography and a statistics-first episode are not represented in this five-episode set. Add them in a later expanded stress set if a suitable production episode and render are available; do not fabricate one.
- This document records episode-manifest selection only. It does not assert that the MP4s have been rendered, downloaded, or visually approved.

## Media and evidence inventory

| Evidence | Current verified state |
|---|---|
| Native episode JSON | Available in the repository for all five selected episodes. |
| Tracked MP4 files for this five-episode set | None identified in the repository tree at selection time. |
| EP089 isolated native preview | A separate preview workflow/PR is documented in the repository conversation; the corrected preview was pending in the latest recorded status. Do not treat an older or mismatched artifact as accepted evidence. |
| Frame captures / contact sheets | Not yet collected. |
| Audio, caption timing, safe-area and scene-relevance review | Not yet performed for this fixed sample. |

## Required capture record for each episode

When the matching render artifact becomes available, add its immutable workflow run URL, artifact name, source/content ref, renderer ref, output filename, duration, resolution, language, and capture timestamp. Record frame timestamps reviewed and defects with severity. Keep source manifests and rendered artifacts distinguishable.

## Acceptance criteria for Task 1.1

- [x] Select five distinct AInation episodes from committed manifests.
- [x] Cover multiple visual-storytelling archetypes and document coverage gaps.
- [x] Record repository-relative source paths and evidence status.
- [ ] Obtain five corresponding MP4 artifacts from the intended renderer/content revisions.
- [ ] Verify artifact-to-manifest identity, duration, resolution, and language.
- [ ] Create consistent frame/contact-sheet captures for later QC tasks.
- [ ] Record baseline observations without changing production output.

## Next action

Use isolated, render-only previews for the selected episodes. Prioritize the exact renderer/content refs and confirm that artifacts correspond to the selected manifest revisions before Task 1.1 is marked complete.


## Branch synchronization note — 2026-12-24T17:52:17+05:30

The baseline-only branch was refreshed against the latest `main` after one new main commit landed. The five-episode selection and evidence requirements are retained. Matching rendered MP4 artifacts and frame-level evidence remain outstanding; this is not visual acceptance.


## Render artifact audit — 2026-12-24T17:54:21+05:30

- Rechecked all five selected episode manifests on `main`: EP004, EP035, EP049, EP069 and EP089 are present and `status=ready`.
- No inspected existing artifact has yet been verified as a render of these five selected episode/revision pairs. Do not use similarly named or unrelated episode artifacts as baseline evidence.
- The repository already has an isolated workflow: `.github/workflows/aination-native-episode-preview.yml`. It accepts one episode per manual dispatch, checks out explicit content and renderer refs, uses free Kokoro, provides no publishing credentials, keeps state runner-local and uploads a private review artifact for seven days.
- Owner dispatch inputs: episode `ep004`, `ep035`, `ep049`, `ep069`, or `ep089`; `content_ref=main`; `renderer_ref=main`. Run once per episode. Workflow page: https://github.com/ambujkhanna/youtube-studio-automation/actions/workflows/aination-native-episode-preview.yml
- The connected GitHub actions integration does not expose workflow dispatch, so these five manual dispatches must be started by the repository owner. No render was dispatched from this session.
- PR #55 is synced to current `main`: 3 commits ahead / 0 behind, three documentation files. No Actions run or commit status was returned for current head `4d17dc2e0a95953cda47dfebe0163c642caad5bc`; this is documentation-only and no production workflow was triggered.
- Task 1.1 remains open until matching MP4s, artifact-to-manifest identity and frame captures are verified.


## 2026-12-24T18:15:28+05:30 — Current merge-readiness checkpoint (PR #55)

- PR state: open; GitHub currently reports `mergeable=true`; branch is 0 commits behind `main`.
- CI: Documentation-only branch; no PR workflow run was returned for its current head.
- Overall initiative status: **not complete / not yet approved for merge as a completed baseline**. The five selected episode MP4s per channel, artifact-to-manifest verification, frame/contact-sheet extraction and documented visual observations are still outstanding.
- Remaining merge gates: (1) obtain the ten isolated preview renders using the documented safe workflow inputs; (2) verify all ten artifacts match the intended episode and current source revisions; (3) extract and review representative frames for relevance, scene variety, text legibility, character/person presence, transitions and narration alignment; (4) record findings and any required fixes in this repository's docs with a fresh timestamp; (5) run required CI and review the final PR diff.
- Estimate: after the ten renders are available, allow approximately 1–2 working days for artifact inspection, frame review, fixes and regression checks. If a substantive renderer defect is found, add time based on its scope. No fixed calendar merge date is promised before render evidence exists.
- No merge, production publish, live-channel change or credential change has been performed. Owner approval remains required.


## 2026-12-24T18:15:28+05:30 — Current merge-readiness checkpoint (PR #55)

- PR state: open; GitHub currently reports `mergeable=true`; branch is 0 commits behind `main`.
- CI: Documentation-only branch; no PR workflow run was returned for its current head.
- Overall initiative status: **not complete / not yet approved for merge as a completed baseline**. The five selected episode MP4s per channel, artifact-to-manifest verification, frame/contact-sheet extraction and documented visual observations are still outstanding.
- Remaining merge gates: (1) obtain the ten isolated preview renders using the documented safe workflow inputs; (2) verify all ten artifacts match the intended episode and current source revisions; (3) extract and review representative frames for relevance, scene variety, text legibility, character/person presence, transitions and narration alignment; (4) record findings and any required fixes in this repository's docs with a fresh timestamp; (5) run required CI and review the final PR diff.
- Estimate: after the ten renders are available, allow approximately 1–2 working days for artifact inspection, frame review, fixes and regression checks. If a substantive renderer defect is found, add time based on its scope. No fixed calendar merge date is promised before render evidence exists.
- No merge, production publish, live-channel change or credential change has been performed. Owner approval remains required.


## 2026-12-24T18:16:27+05:30 — Current merge-readiness checkpoint (PR #55)

- PR is open, GitHub reports mergeable=true, and branch is 0 commits behind main.
- CI: no PR workflow run was returned for this documentation-only branch's current head.
- Initiative is not complete: the five selected episode MP4s, artifact-to-manifest verification, frame/contact-sheet extraction and visual observations remain outstanding.
- Remaining gates: obtain the five isolated preview renders with content_ref=main and renderer_ref=main; verify episode and source revision; extract/review frames for relevance, variety, legibility, character/person presence, transitions and narration alignment; document findings and fixes; run final CI and review the diff.
- Estimate after renders are available: approximately 1–2 working days for inspection, fixes and regression checks. A substantive renderer defect may extend this. No fixed merge date before evidence exists.
- No merge, publish, live-channel change or credential change. Owner approval remains required.


## 2026-12-24T18:16:27+05:30 — Current merge-readiness checkpoint (PR #55)

- PR is open, GitHub reports mergeable=true, and branch is 0 commits behind main.
- CI: no PR workflow run was returned for this documentation-only branch's current head.
- Initiative is not complete: the five selected episode MP4s, artifact-to-manifest verification, frame/contact-sheet extraction and visual observations remain outstanding.
- Remaining gates: obtain the five isolated preview renders with content_ref=main and renderer_ref=main; verify episode and source revision; extract/review frames for relevance, variety, legibility, character/person presence, transitions and narration alignment; document findings and fixes; run final CI and review the diff.
- Estimate after renders are available: approximately 1–2 working days for inspection, fixes and regression checks. A substantive renderer defect may extend this. No fixed merge date before evidence exists.
- No merge, publish, live-channel change or credential change. Owner approval remains required.


## Media capture and preliminary review — 2026-12-25T15:05:00+05:30

Two of the five selected AInation episodes now have matching, verified MP4 artifacts from successful main-branch runs:

| Episode | Workflow run / artifact | Source commit / manifest | MP4 evidence |
|---|---|---|---|
| EP049 | [Run #51626650681](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51626650681), artifact 17786416496 (daily-short-151) | main @ ff5906e8f24c46dd24eadf5992e5a5b13e3a4eeb; episode manifest blob 21e6b77ddf7eaabcc30f1da9f668d65f9b718d7e; same content as current main | AInation_ep049.mp4; 80.277 s; 1080×1920; 24 fps; AAC |
| EP089 | [Run #51571810315](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/51571810315), artifact 17764446252 (daily-short-149) | main @ e64f8c8b13b3f2a358ac6919eef84f41d39a60ed; episode manifest blob 2c1b9dcd191edb34434a0c2442511920da9a9581; same content as current main | AInation_ep089.mp4; 88.405 s; 1080×1920; 24 fps; AAC |

### Preliminary visual review

- Both videos were sampled every two seconds and reviewed as contact sheets, with full-resolution spot checks.
- No near-black or identical adjacent samples were detected in the sampled frames.
- EP049: Host/Client/Server board is readable and relevant. The later shield/“Host checks. Server validates.” board remains for an extended section while narration advances; a more active request/validation sequence would improve narration-to-visual progression.
- EP089: Opening AI-code/proof comparison is relevant, but a lightbulb visual persists through much of the proof explanation. This is too generic for the technical details and should be replaced with proof/check/result-specific visual beats.
- These are preliminary sample observations, not final visual acceptance.

### Remaining baseline work

- [x] Verify matching EP049 and EP089 MP4s, run IDs, source commits, manifest identity and media metadata.
- [ ] Obtain matching EP004, EP035 and EP069 MP4s.
- [ ] Commit/reconcile the reviewed frame captures and timestamped defect notes into the evidence record.
- [ ] Complete the full five-episode comparison and regression review.

Task 1.1 is now **2/5 rendered episodes**, not complete.


## Storyboard-plan audit — 2026-12-25T15:21:00+05:30

The latest CI audit of the five selected manifests reports two review warnings:

- EP049, line 8: process narration describes host policy checks, client request and server validation, but the current board is a single shield/summary card. Recommended follow-up: a cue-timed Host → Client → Server sequence.
- EP069, line 2: the ingestion/extraction narration has no explicit board. Recommended follow-up: a short extraction/OCR/parsing flow.

EP004's cue-driven steps boards are accepted by the refined audit; EP035 and EP089 have no warnings under the current conservative rules. These are planning findings only; the rendered EP049/EP089 visual reviews above remain the source for actual media observations.


## EP089 renderer defect follow-up — 2026-12-25T15:26:00+05:30

The EP089 sampled frames showed a generic lightbulb instead of the authored Rattle proof visuals. Source inspection found the Rattle scene import/registration had been escaped into a comment by literal newline characters; the camera focus allowlist also omitted the Rattle scene type. Draft fix: [PR #59](https://github.com/ambujkhanna/youtube-studio-automation/pull/59). A fresh render-only preview is still required after approval; the current EP089 artifact remains the pre-fix baseline and must not be treated as post-fix evidence.


## Candidate baseline visual fixes — 2026-12-25T15:30:00+05:30

Draft [PR #60](https://github.com/ambujkhanna/youtube-studio-automation/pull/60) adds cue-timed flow boards to EP049 line 8 (Host checks → Client sends → Server validates) and EP069 line 2 (Read file → Extract text → OCR scans → Parse tables). Unit and manifest validation checks passed. These are candidate changes only; new render artifacts and frame reviews are required before marking them visually accepted.


## OCR safe-area pilot — 2026-12-25T15:55:00+05:30

A local Tesseract pilot was run on the EP049 and EP089 artifacts using the same conservative settings planned for the preview QC: English OCR, page-segmentation mode 6, 8-second cadence after the opening transition, 1% edge margin, and filtering for low-confidence/small/icon-like detections. No remaining OCR text boxes entered the edge margin in the inspected samples. This is a sampled warning signal, not proof that all captions or labels are unclipped.
