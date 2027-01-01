# AInation Studio — current state audit and remaining execution plan

**Audit date:** 2026-12-14 (Asia/Kolkata)  
**Repository:** `ambujkhanna/youtube-studio-automation`  
**Scope:** AInation Studio only. CurioKids remains separate.  
**Purpose:** This is the current cross-workstream snapshot. It supersedes stale status statements in older dated handoffs where they conflict with the verified PR/run state below. Historical notes remain useful for chronology.

## 1. Executive assessment

Recent work has materially improved AInation's direction in three independent tracks:

1. **Visual production:** PR #35 consolidates the storyboard/runtime work and adds an isolated Motion Canvas RAG case-study pilot.
2. **Editorial/content:** PR #42 adds 40 native technical episodes (EP049–EP088), expanding the channel into MCP, agents, advanced RAG and model/inference engineering.
3. **Growth/analytics:** PR #11 contains a separate analytics/growth workstream.

Do not treat these as one merge or one acceptance gate. Keep all three PRs draft until their own checks and owner-review criteria are met.

## 2. Live repository/PR snapshot

| Track | PR / branch | Verified head | Main comparison | State |
|---|---|---|---|---|
| Visual production | [#35](https://github.com/ambujkhanna/youtube-studio-automation/pull/35), `feature/visual-storytelling-engine` | `44f5021100cf76406cdc5e7e18953276bfefd2ee` | 356 ahead / 3 behind; diverged | Open, draft, GitHub says mergeable |
| Technical content | [#42](https://github.com/ambujkhanna/youtube-studio-automation/pull/42), `content/aination-40-technical-episodes` | `0adb3bcfe0ed7131816dec24263ffb6619b2c724` | 146 ahead / 2 behind; diverged | Open, draft, GitHub says mergeable |
| Growth/analytics | [#11](https://github.com/ambujkhanna/youtube-studio-automation/pull/11), `feat/shared-growth-audit-2026-11` | `376192af3edc9e262daaef64c19b19cb3bfd84d7` | 119 ahead / 2 behind; diverged | Open, draft, GitHub says not mergeable |

PRs #36, #37, #38 and #41 are closed/merged; their work is represented in the consolidated visual branch. Do not revive them as parallel implementation tracks. PR #42 is independent of PR #35: its episode JSON deliberately uses scene types supported by current main rather than depending on the unfinished visual engine. PR #11 is also independent and must not be mixed into either content or renderer changes.

## 3. Recent changes reviewed

### 3.1 Visual production — PR #35

- Persistent storyboard runtime, cue-based scene changes, RAG visual planning, caption layout work and long-form ASS style correction are present in the branch.
- A new `motion-canvas/` workspace adds an authored seven-beat RAG case study: source document → question → retrieval → selected passage → model context → cited answer → retrieval caveat.
- This treatment follows the latest direction to explain one evidence-led example using app-like screens rather than forcing a complex architecture diagram into the pilot.
- The Motion Canvas README explicitly says it is isolated and not connected to the Python production pipeline.
- `motion-canvas/package.json` currently exposes only `serve`; export is described as a manual Video (FFmpeg) editor action. No automated render/test script is defined.
- The scene uses fixed short waits between beats (about 1.7 seconds plus transitions), not the timing of the Dad–Teen narration. It contains no narration/audio track or synchronized dialogue-caption layer. Therefore it is a visual storyboard prototype, not yet a finished episode renderer.
- The isolated GitHub preview workflow runs `python pipeline/daily.py --dry-run`; it does not build or export Motion Canvas. Its path filters do not include `motion-canvas/**`. A successful Python preview cannot validate the Motion Canvas scene.
- Current preview workflow run [#49355255527](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49355255527) was observed in progress at the audit: checkout, path validation, dependency installation and Kokoro model preparation succeeded; the Python render/QC step was still running; no artifact was listed yet. Recheck before treating it as complete. The default script input is `scripts/what-is-rag-evidence.txt`, but confirm the actual checked-out SHA and script in logs/artifact.
- Earlier run [#49129595981](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49129595981) rendered `scripts/what-is-rag.txt`, not the evidence-led pilot. It is not evidence of acceptance for the new treatment.
- PR #35 changes `custom/state.json`; preserve the feature-branch RAG upload record and do not overwrite it from main. No production state should be mutated as part of visual QA.

### 3.2 Content expansion — PR #42

- Adds 40 native `episodes/<folder>/episode.json` files, EP049–EP088; earlier `scripts/tech-*.txt` drafts were removed from that branch.
- Sequence: EP049–058 MCP/agent coordination; EP059–068 production agents; EP069–078 advanced RAG; EP079–088 context/reasoning/inference/model systems.
- All 40 passed the repository's actual `pipeline/validate_episode.py` and content gates in run [#49075195398](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49075195398). The PR's validation workflows also passed on the recorded head.
- Representative samples inspected: EP049 (MCP host/client/server), EP061 (coding-agent harness), EP070 (hybrid BM25/vector retrieval), EP083 (inference serving/KV cache). The Dad–Teen structure and engineering mechanisms/trade-offs are present.
- The content source register is a batch-level reference list. The editorial playbook requires claim-to-source mapping; a per-episode source/claim matrix is still needed for high-risk and version-sensitive claims.
- The verified queue has EP044–EP048 before EP049. `episodes/state.json` is unchanged. Do not edit state to force episode selection; verify the real scheduler ordering after branch integration.
- No MP4 render review has been established for the four representative episodes. Static validation does not prove timing, board fit, caption readability, or technical accuracy in the rendered result.

### 3.3 Growth and analytics — PR #11

- Remains a separate open draft with a diverged branch and GitHub currently reports it not mergeable.
- Keep its analytics, topic-fit, playlist-planning and reporting changes separate from the visual/content acceptance path.
- Re-audit conflicts and current API availability only after the content and renderer priorities are stable. Do not change live playlists, metadata or publishing settings without explicit approval.

## 4. Prioritized remaining work

### P0 — Establish a valid RAG pilot render and review

1. Recheck run #49355255527: final conclusion, exact branch/SHA, actual script input, output duration and artifact. Do not infer success from a running job or from CI.
2. If the Python evidence-script render completed, inspect it as a diagnostic for the existing Python pipeline only. Do not label it a Motion Canvas acceptance render.
3. Build and export the Motion Canvas scene at 1080×1920. Add a reproducible command/CI path (or document a reliable manual export if automation is not yet feasible), TypeScript/build checks and a deterministic artifact location.
4. Align the seven visual beats to the actual evidence-script narration/TTS timing. The scene must cover the complete dialogue, not finish after seven short fixed waits. Add Dad–Teen voice and caption treatment only if the pilot is intended to be a complete episode; otherwise label it clearly as a visual animatic.
5. Review the complete MP4 systematically at phone size: all text fit, safe margins, evidence highlighting, transitions, pacing, source/citation legibility, retrieval-failure caveat, audio/caption synchronization and ending.
6. Fix and rerender until the pilot is owner-reviewable. Keep PR #35 draft; do not merge or publish.

### P0 — Validate the EP049–EP088 content batch

1. Preserve the 40-file static validation result; do not rerun unchanged checks without a new code/content revision.
2. Create or verify a least-privilege, artifact-only native-episode render route. The PR #35 custom-script preview is not a native-episode renderer and must not be assumed to cover PR #42.
3. Render four representative episodes in render-only mode: EP049 (MCP), EP061 (coding agent), EP070 (hybrid RAG), EP083 (inference serving). Verify selected episode IDs and branch/SHA in each run.
4. Review the complete outputs for Dad–Teen continuity, scene changes, cue timing, caption readability, board overflow and accurate technical flow. Fix common renderer defects once, then rerender the affected samples.
5. Add a per-episode claim/source register or concise references in episode metadata/docs for claims that are version-sensitive or easy to misstate.
6. Verify queue order EP044–EP048 → EP049–EP088 without mutating production state. Keep PR #42 draft until owner review.

### P1 — Finish shared visual/caption quality

1. Implement and validate expressive on-screen dialogue captions separately from SRT upload tracks: multiple intentional typography treatments, semantic phrase emphasis, speaker distinction and word-timing alignment.
2. Review an actual 16:9 long-form sample for caption size/margins and board collision. The ASS override has regression coverage, but visual proof is still outstanding.
3. Make missing/failed scene rendering a visible QC failure or explicit warning; a successful MP4 must not silently omit important visuals.
4. After RAG acceptance, render/review tokenization as a separate second visual acceptance example. Do not expand into more visual-engine features before these two examples pass.

### P1 — Reconcile branch drift safely

1. Inspect the three main-only commits affecting PR #35 and the two main-only commits affecting PR #42 before rebasing/merging either branch. Do not blindly rebase.
2. Preserve the owner-directed keep-both conflict resolutions and the feature-branch `custom/state.json` record.
3. Keep PR #42 independent from PR #35 during its validation because its JSON uses main-supported scene types. Decide merge order only after representative render acceptance and conflict review.
4. Re-audit PR #11 separately; its current non-mergeable state requires conflict analysis, not a blind merge.
5. Never merge, close, retarget, publish or mutate production state without explicit owner approval.

### P2 — Channel maturity and operations

- Complete the technical-depth rubric and per-episode sourcing workflow in the editorial playbook.
- Produce one detailed technical-video pilot to prove the hybrid Shorts + long-form strategy.
- Investigate the Kaggle asset-generation handoff from run #49123290120.
- Revisit analytics/growth and topic selection once the new technical library has real performance data.
- Keep new recurring spend at zero unless explicitly approved.

## 5. Acceptance gates

| Gate | Required evidence | Status |
|---|---|---|
| RAG evidence pilot | Correct Motion Canvas export, narration-aligned complete MP4, full phone-size review | Open |
| Native episode batch | Four representative MP4s, queue-order verification, technical/content review | Open |
| On-screen captions | Automated timing/style tests plus portrait MP4 review | Partial / open |
| Long-form captions | Actual 16:9 render review | Open |
| Scene QC | Missing/failed visuals surfaced and regression-tested | Open |
| Tokenization | Separate render and owner visual acceptance after RAG | Not started for current acceptance |
| Branch integration | Drift/conflict review and owner approval | Open |
| Growth/analytics | PR #11 conflict review and safe validation | Deferred |
| Detailed-video format | One reviewable long-form pilot | Open |

## 6. Safety and scope

- AInation only; do not mix CurioKids assets, branding, scripts or repo work.
- Do not merge/close PRs, alter `main`, publish/upload/schedule content, modify live channel settings, secrets, OAuth, billing, playlists or production state.
- Render workflows must be demonstrably artifact-only and least-privilege. Do not use the scheduled/publish workflow as a visual test.
- Prefer free tools and existing GitHub Actions limits. Do not add paid API/model dependencies.
- Continue review-first PRs; owner manually approves integration.
- Do not claim continuous monitoring. Workflow status is checked when the workstream is resumed.

_Last verified: 2026-12-14. Recheck live run #49355255527 before updating its status._
