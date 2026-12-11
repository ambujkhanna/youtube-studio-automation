# AInation Studio repository audit and pending work

**Audit date:** 2026-12-09 (Asia/Kolkata)  
**Repository:** https://github.com/ambujkhanna/youtube-studio-automation  
**Audited base:** `main` at `0709a69b213b52f8d2c6f073184e9997e97979ab`  
**Working integration branch:** `feature/visual-storytelling-engine`  
**Active integration PR:** [#35](https://github.com/ambujkhanna/youtube-studio-automation/pull/35)  
**Purpose:** Establish one current, evidence-based backlog and handoff. This is a repository/branch audit, not a claim that every workflow or generated MP4 was executed in this session.

## 1. Executive status

AInation has a substantial, functioning production automation codebase on `main`: daily Shorts and weekly long-form workflows, episode/custom-script conversion, TTS, rendering, subtitle-track upload, metadata/upload, social posting, art discovery, trend radar, and analytics/growth modules. The repository contains 48 numbered Short episode folders (ep001–ep048), 8 long-form episode folders (L01–L08), and a set of 20 AI-concept scripts.

The largest remaining gap is **not basic automation**. It is editorial and visual quality for the channel's newly confirmed positioning: professional AI and technology knowledge for technology professionals, especially engineers, architects, technical leads and managers. The user selected professionals as the primary audience and Shorts plus detailed technical videos as the format.

Three presentation requirements must be treated as core product capabilities:
1. Hand-drawn visual storytelling for conceptual explanations.
2. Formal, accurate, professional architecture/sequence/data-flow diagrams for technical topics.
3. Kinetic dialogue captions: expressive typography, selected keyword emphasis, and phrase-level synchronization with spoken dialogue.

The existing scene engine is primarily a deterministic, predefined board/scene renderer. The planner is rule-based, not general semantic storyboard generation. The current RAG architecture prototype uses a basic horizontal card flow and was rejected by the user as visually childish and frame-order unstable. The tokenization prototype is also an interim scene implementation. Neither should be treated as accepted visual quality.

**Do not merge PR #35 to main yet.** Its three CI workflows passed on the audited head, but this proves code/test contracts only; the actual MP4 output has not passed user review.

## 2. Audit coverage and limitations

Inspected:
- Recursive file tree of `main` (GitHub reported `truncated=false`).
- All branch names returned by GitHub (9 branches).
- All repository PRs returned by the open/closed PR listing (PRs #1–#35, including the currently relevant open PRs).
- Ahead/behind comparisons for the active visual branches and the outstanding growth/art/roadmap branches.
- Core project docs, channel configuration, visual planner/scenes, script conversion, subtitle-track module, validation module, key GitHub Actions workflows, and PR file lists/statuses.
- Latest available PR workflow runs for PRs #10, #11, #23, #25 and #35.

Not performed in this audit:
- No local clone, complete local test suite, render, frame-by-frame MP4 inspection, live YouTube upload, scheduled run or publishing action.
- No secret values or account credentials inspected.
- Workflow status is not equivalent to end-to-end operational verification.

## 3. Current channel direction (confirmed 2026-12-09)

**Positioning:** Professional AI & Technology Engineering. Move from casual, high-level AI definitions to technically useful explanations of how systems are designed, built, integrated, secured and operated.

**Primary audience:** Technology professionals (the user's selection): software/AI engineers, solution/software architects, technical leads and engineering managers. Keep serious learners able to follow, but do not dilute engineering depth.

**Format:** Hybrid — Shorts plus detailed technical videos (the user's selection). Shorts should teach one meaningful engineering concept; complex subjects should be expanded into connected series or detailed videos.

**Recommended content pillars:**
1. AI architecture and system design — RAG, agentic systems, vector stores, LLM application architecture, multi-agent systems.
2. AI engineering internals — tokenization, embeddings, transformers, attention, inference, context windows, quantization, fine-tuning.
3. Building AI applications — tool calling, MCP, orchestration, APIs, evaluation and observability.
4. Enterprise AI and security — identity, authorization, privacy, governance, prompt injection and secure architectures.
5. Production AI engineering — deployment, GPU/inference infrastructure, latency, scaling, cost, monitoring and reliability.

**Editorial quality bar:** Every technical episode should explain a real mechanism or architecture, why its components exist, how data/control moves, at least one engineering decision or trade-off, and relevant limitations. Verify claims and source technical facts. Avoid scripts that only define terms or list benefits.

**Strategy implementation gap:** `channels/aination-studio/channel.config.json` still says broad AI/technology for a global audience and `youtube_shorts`; it does not yet encode the newly selected professional audience, hybrid format, five pillars, technical-depth rubric or series strategy. Update config and supporting playbook in a dedicated change after the strategy is translated into machine-readable fields. Note that the config itself says the live pipeline does not read it; repo variables and Python code remain operational settings.

## 4. Main branch: what exists

### Production and publishing
- Daily Short workflow: `.github/workflows/daily-short.yml`.
- Weekly long-form workflow: `.github/workflows/weekly-long.yml`.
- Weekly art workflow: `.github/workflows/weekly-art.yml`.
- Topic radar and analytics workflows are present.
- Core pipeline modules include `daily.py`, `episode_engine.py`, `script2episode.py`, `tts.py`, `scenes.py`, `subtitles.py`, `upload_youtube.py`, `analytics.py`, `growth.py`, `radar.py`, `art_queue.py`, and related helpers.
- Initial privacy guardrail in channel config says uploads remain private pending YouTube API audit; owner manually publishes/schedules in Studio. Verify live workflow variables and actual YouTube state before changing this.

### Content library
- 48 numbered Short episodes (`ep001`–`ep048`).
- 8 long-form episodes (`L01`–`L08`).
- 20 AI-concept custom scripts in `scripts/ai-concepts-*`.
- The content library has not yet been re-audited against the newly professional positioning. Treat this as a content-gap and refactoring task, not an assumption that all existing episodes are suitable.

### Visual system
- Existing `pipeline/scenes.py` supports multiple predefined animated scenes and board types.
- `pipeline/visual_planner.py` uses deterministic regex/keyword rules for a limited set of visual families.
- `pipeline/validate_episode.py` validates episode/board schemas and constraints.
- Existing visuals include 2D Dad/Teen characters, classic studio environment, generated/icon/photo boards, and progressive scene builders.
- The current system does not yet implement a general storyboard model with persistent objects, fixed scene coordinates, explicit draw/reveal/update actions, stable topology, or a professional multi-layer diagram layout engine.
- User's reference storyboard is the acceptance reference for progressive drawing and visual continuity. The failed RAG preview is a clear rejection of the current horizontal-card design.

### Captions
- `pipeline/subtitles.py` generates/upload caption tracks (SRT) from existing timing data; it is not the on-screen kinetic caption renderer.
- PR #25 adds documentation only. No implementation of mixed typography, semantic keyword highlights, phrase-level animation or style hints has been made on main.
- Keep YouTube caption-track generation separate from the on-screen dialogue overlay.

### Analytics and growth
- Analytics/growth modules and workflows exist on main, but the substantial open PR #11 contains additional analytics, growth, playlist planning and reach-reporting work.
- Do not assume PR #11 is safe to merge: it is heavily diverged from main and requires a careful rebase/integration review and full CI.

## 5. Branch and PR audit

Ahead/behind counts below compare each branch to `main` at the audit SHA. Counts are GitHub compare results, not a recommendation to merge.

| Branch | PR | Main-relative status | Audit decision |
|---|---:|---:|---|
| `main` | — | baseline | Current production baseline |
| `feature/visual-storytelling-engine` | #35 open | 26 ahead / 0 behind | **Only active visual-engine integration branch**; keep draft/review-only and do not merge until rendered outputs pass review |
| `feature/technical-architecture-visuals` | #32 closed | 17 ahead / 0 behind | Superseded by #35; preserve as historical source until cleanup approved |
| `feature/tokenization-visual-storytelling` | #34 closed | 9 ahead / 0 behind | Superseded by #35; contains dry-run state mutation that was intentionally not carried over |
| `feature/visual-explanation-engine` | PR #21 merged historically | 17 ahead / 19 behind (diverged) | Historical branch; inspect whether any unique commits are unmerged before deletion/archive |
| `feat/kinetic-transcript-styling-2026-12` | #25 open | 2 ahead / 14 behind | Documentation-only design branch; port plan into #35, then close/supersede PR #25 after confirming preservation |
| `feat/shared-growth-audit-2026-11` | #11 open | 107 ahead / 35 behind | Major growth/analytics work; not a duplicate of visual engine. Rebase/audit independently; preserve valuable work and avoid blind merge |
| `fix/aination-weekly-art-discovery-2026-12` | #23 open | 15 ahead / 15 behind | Separate art-queue fix; review tests and conflict/rebase against main; decide independently |
| `docs/channel-growth-roadmap-2026-11` | #10 open | 23 ahead / 44 behind | Documentation/roadmap work overlaps with #11; reconcile with #11 and current strategy, then close/supersede or update |
 
Other PRs returned by the audit: #1–#4, #13–#14, #19, #21–#22, #26–#27 are closed and merged. PR #32 and #34 are closed but **not merged**; their work is carried selectively by #35. PR #10, #11, #23, #25 and #35 were open at audit time.

### PR validation snapshot
- PR #35 head `8d2cc753da8a2fbfd0f8d877611de2931d5d4f7b`: three checks completed successfully — Growth engine tests, Automatic visual planner checks, Visual explanation engine checks. Mergeable according to GitHub at audit time.
- PR #23: Growth engine tests passed on the returned head; other validation/render review remains outstanding.
- PR #10, #11 and #25: no PR workflow runs were returned for the inspected head SHAs. Do not mark CI as passed.
- No end-to-end rendered MP4 for tokenization/RAG was inspected during this audit.

### Branch hygiene actions still pending
- Close/supersede PR #25 only after its transcript design is copied into the unified branch.
- Keep PR #35 as the single visual-engine PR.
- Reconcile PR #10 with #11 (likely overlapping roadmap documentation) before closing either.
- Rebase/audit PR #11 and PR #23 separately; do not mix growth/art changes into the visual-engine branch without a concrete dependency.
- Archive/delete obsolete feature branches only after checking for unique commits and preserving any unique work. Branch deletion is a separate explicit cleanup step; no branch was deleted during this audit.

## 6. Prioritized pending task backlog

### P0 — Strategy and source-of-truth documentation
- [ ] Update `channels/aination-studio/channel.config.json` for professional technology audience, hybrid Shorts + detailed videos, five content pillars, technical depth, sourcing and series strategy.
- [ ] Create/update an AInation professional editorial playbook: audience promise, voice/tone, episode structure, depth rubric, acceptable sources, technical fact-check checklist, series rules and examples.
- [ ] Audit all 48 Shorts, 8 long videos and 20 custom scripts against the new positioning. Classify: retain, deepen/rewrite, combine into series, or retire; do not mass-rewrite before this inventory.
- [ ] Keep `PLAN.md`, `PROGRESS.md`, `CONVERSATION.md`, `AGENT_HANDOVER.md` and this backlog synchronized at every meaningful milestone.

### P1 — Unified visual storytelling engine (PR #35)
- [ ] Keep one active branch/PR for visual-engine work.
- [ ] Design a storyboard intermediate representation: scenes, persistent objects, stable IDs, fixed coordinates/anchors, layers/groups, edges/connectors, draw/reveal/update/highlight/move/remove actions, timing and narration cues.
- [ ] Separate layout/topology from animation state. Rendering another frame must never reorder nodes or change component coordinates unexpectedly.
- [ ] Implement hand-drawn stroke/reveal and progressive object drawing for conceptual stories.
- [ ] Implement formal architecture/sequence/data-flow layouts: layers, boundaries, branches, stores, services, protocols, request/response paths, labels and directional connectors.
- [ ] Add deterministic layout and ordering contracts; validate graph topology, stable object IDs/coordinates, connector endpoints, overlap, bounds and label legibility across frames.
- [ ] Keep RAG ingestion and retrieval as separate, technically correct flows; do not squeeze both into a single horizontal card row.
- [ ] Keep tokenization as a second representative storyboard example.
- [ ] Render actual portrait MP4s for both examples and review representative frames plus the full motion before asking for merge.
- [ ] No merge to main until user approves visual output.

### P1 — Kinetic on-screen dialogue captions
- [ ] Port `docs/TRANSCRIPT_STYLING_PLAN.md` from PR #25 into the unified branch.
- [ ] Design separate on-screen caption rendering; do not confuse it with YouTube SRT caption tracks.
- [ ] Support a small set of complementary font families/weights, phrase grouping, one or two semantic keyword highlights, restrained accent colours/capsules/underline and speaker identity.
- [ ] Support optional script metadata (`text_style`, `highlight`, `emphasis`) with conservative automatic selection when absent.
- [ ] Synchronize phrase/keyword emphasis with actual word timing; maintain complete sentence readability and avoid karaoke-style highlighting of every word.
- [ ] Preserve safe margins, contrast, readability, no overlap with characters/diagram/CTA; provide graceful fallback for all existing scripts.
- [ ] Add tests for parsing, style fallback, missing/unmatched keywords, long text/wrapping, speaker styles and timestamp alignment.
- [ ] Render AInation sample dialogue and inspect actual portrait frames/video before enabling by default.

### P1 — Technical editorial quality and content pipeline
- [ ] Define a technical episode brief schema: audience level, prerequisites, learning outcome, architecture/mechanism, key terms, engineering trade-off, failure modes/limitations, sources, practical takeaway.
- [ ] Add source collection and technical fact-check gates for factual scripts; citations should support claims, versions and dates where relevant.
- [ ] Add a content-depth validator/review rubric to flag definition-only scripts, unsupported claims, unexplained acronyms, missing trade-offs and missing practical value.
- [ ] Rebuild the 20 AI-concept scripts into a coherent learning path (tokens → embeddings → transformers/attention → inference → RAG → agents/tool calling/MCP → evaluation/security/production).
- [ ] Develop detailed technical video format alongside Shorts; define episode length, chapters, diagrams, examples, code/demo policy and production feasibility.
- [ ] Create a first 8–12 episode professional series plan, prioritized by audience value and dependency order.

### P2 — Growth, analytics and playlist work (PR #11 / #10)
- [ ] Audit PR #11's 107 commits / 20-file diff against current main; identify unique features, tests, migrations, docs and workflow side effects.
- [ ] Compare PR #10 roadmap docs with PR #11 and this newly confirmed professional positioning; consolidate duplicate/outdated roadmap material.
- [ ] Rebase/integrate growth work in a separate branch; run full CI and inspect analytics API scopes, data retention, quota and workflow permissions.
- [ ] Verify OAuth refresh-token setup and a real read-only analytics collection using a safe manual workflow run; never alter upload token while fixing analytics.
- [ ] Verify playlist planning and reach reporting with representative real/exported analytics data; distinguish tested fixtures from live API data.
- [ ] Keep all recommendations evidence-led; do not let trend selection override professional channel fit or technical accuracy.

### P2 — Weekly art discovery (PR #23)
- [ ] Review the art-queue diff and test intent against current main.
- [ ] Rebase the branch and run art-queue unit tests plus relevant growth/visual tests.
- [ ] Run the weekly-art workflow in artifact/review mode first; inspect generated asset quality, rights/provenance and installation safety.
- [ ] Confirm it does not overwrite accepted art or trigger unapproved paid services.
- [ ] Merge only after CI and a human asset review.

### P2 — Production reliability and safety
- [ ] Review every workflow's triggers, permissions, concurrency, timeouts, cache/artifact retention and path filters.
- [ ] Verify dry-run mode truly skips upload, public publishing, schedule mutation and episode-state persistence; check each action path separately.
- [ ] Verify YouTube API upload privacy behavior, channel destination and current API-audit restriction before changing publishing.
- [ ] Confirm social-posting destination/credentials and failure behavior; no credentials in logs or repository.
- [ ] Run a safe end-to-end dry-run for one Short and one long-form video; inspect MP4, audio, captions, metadata and QC report.
- [ ] Review cost/resource usage (Actions minutes, artifact/cache storage, Kaggle, external services) against ₹0 additional recurring budget.

### P3 — Branch/repository hygiene and long-term maintenance
- [ ] Resolve the status of PRs #10, #11, #23, #25 after independent review.
- [ ] Archive/delete superseded branches only after unique commit audit: old architecture/token branches, historical visual-explanation branch, and merged legacy branches.
- [ ] Ensure branch cleanup does not delete PR #35 or any unmerged growth/art work.
- [ ] Review old documentation snapshots with 2026-10/11 dates; mark historical sections explicitly and keep current status at the top.
- [ ] Reconcile old three-channel starter-plan assumptions with the current two-channel operating reality (CurioKids is a separate repository; this repo is AInation only).

## 7. Recommended execution order

1. Finish this audit and documentation synchronization (this PR/branch).
2. Preserve PR #25's kinetic-caption design in the unified visual branch.
3. Update the AInation channel strategy/config/playbook to the professional audience and hybrid format.
4. Implement the storyboard data model and stable scene-state renderer.
5. Implement kinetic caption renderer as a parallel layer using the same narration timing.
6. Build RAG as the first integrated acceptance video; tokenization as the second.
7. Render and inspect real MP4s; revise until user-approved.
8. Independently reconcile PR #11/#10 growth work and PR #23 art discovery.
9. Re-audit operational workflows, dry runs, cost and publishing safety.
10. Clean obsolete branches only after preservation/unique-commit checks.

## 8. Working rules for future sessions

- One active visual-engine branch/PR: `feature/visual-storytelling-engine` / PR #35.
- No merges to `main` based on CI alone; rendered MP4 review is mandatory for visual changes.
- Do not dispatch a publish/upload workflow as a substitute for a render-only test.
- Preserve the user's current strategy: professional technology audience; Shorts plus detailed technical videos.
- Keep CurioKids changes in its own repository.
- After every meaningful step, update `PLAN.md`, `PROGRESS.md`, `CONVERSATION.md` and `AGENT_HANDOVER.md` (or explicitly record why a file did not need change).

## Addendum — 2026-12-12: RAG render acceptance run

- Actions run #48848866395 was checked against PR #38.
- Verified: branch `feature/aination-storyboard-runtime`; SHA `bb9b494d51f1a4beec411a0c9233e89d124886dc`; exact match to PR #38 head at time checked; event `workflow_dispatch`.
- The six-stage storyboard/caption implementation was last code-tested at `657cf94d9d1c731d144f54323e073d60cf5202fd`; commits after that point through the run SHA were documentation-only.
- Dispatch inputs were not exposed by the available run metadata/log response. Action=render-only dry run and script=`scripts/what-is-rag.txt` remain expected values, not verified facts.
- A one-time automated review was scheduled for 40 minutes after the owner's request. It must verify final run status, checkout SHA, dispatch inputs, sidecar/stage markers, artifact identity and full-timeline visual quality.
- Acceptance checklist: six chapters render in order; no blank board gaps; diagram cards and arrows are legible; labels do not clip/overlap; captions match the intended bold/outlined/yellow-highlighted reference treatment; phrase timing and mobile safe margins are correct.
- Until the MP4 is retrieved and inspected, visual acceptance remains pending and PR #38 must remain draft/open/unmerged.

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
