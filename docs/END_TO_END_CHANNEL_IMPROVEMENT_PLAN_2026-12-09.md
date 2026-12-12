# AInation Studio — End-to-End Channel Improvement Plan

**Created:** 2026-12-09  
**Repository:** `ambujkhanna/youtube-studio-automation`  
**Baseline:** `main` = `0709a69b213b52f8d2c6f073184e9997e97979ab`  
**Visual integration baseline:** `feature/visual-storytelling-engine` / PR #35 (draft; not approved to merge)  
**Purpose:** One ordered, testable plan from the current codebase to the agreed professional AI/technology channel and its visual/content/operational quality bar.

> This plan is specific to AInation. CurioKids has a separate plan in its own repository. Do not share characters, backgrounds, visual styling or content identity between the channels.

## 1. Destination: what “achieved” means

### Positioning
- **Promise:** explain how AI systems are designed, built, integrated, secured and operated—not just define terms or list benefits.
- **Audience:** technology professionals: software/AI engineers, architects, technical leads and engineering managers. Curious serious learners should still be able to follow.
- **Format:** hybrid Shorts plus detailed technical videos.
- **Pillars:** (1) AI architecture/system design, (2) AI engineering internals, (3) building AI applications, (4) enterprise AI/security, (5) production AI engineering.
- **Editorial bar:** explain a real mechanism; why components exist; data/control flow; at least one engineering decision/trade-off; limitations/failure modes; a useful takeaway. Support factual claims with sources.
- **Constraints:** English/global; ₹0 additional recurring spend unless explicitly approved; retain Dad–Teen, existing AInation Studio environment, logo, fonts, voice identity and established presentation. No character/background redesign by default.

### Definition of done
AInation is considered materially upgraded only when:
1. The editorial promise and technical depth are reflected in channel config, playbook, scripts and formats.
2. The visual system can tell a coherent story with persistent objects, stable layouts, progressive drawing/reveal/update and narration-linked timing.
3. Technical diagrams are accurate and professional (layers, boundaries, stores/services, branches, directional connectors, labels and request/response paths).
4. On-screen dialogue captions have deliberate typography, phrase grouping and restrained semantic emphasis synchronized to speech; this is separate from YouTube SRT tracks.
5. RAG and tokenization render as accepted portrait examples; a detailed-video example is separately validated.
6. Existing production, upload privacy, social distribution, state handling, analytics and costs remain safe.
7. A human reviews the MP4; CI passing alone never means visual approval.

## 2. Verified starting point and constraints

### Main branch
- Daily Shorts, weekly long-form, TTS, Skia frame renderer, FFmpeg finishing, QC, YouTube upload, social posting, trend radar, weekly art and analytics/growth modules exist.
- Main contains 48 numbered Shorts (ep001–ep048), 8 long-form episodes (L01–L08) and 20 AI-concept custom scripts.
- `pipeline/visual_planner.py` is a deterministic keyword/regex planner with a small number of visual families; it is not a semantic storyboard generator.
- `pipeline/scenes.py` contains predefined scene builders. It does not yet provide the complete persistent-object storyboard model described below.
- `pipeline/finish.py` currently creates ASS dialogue captions with fixed font/style and per-word speaker-colour emphasis. It is not the desired phrase-level expressive caption system.
- `pipeline/subtitles.py` creates YouTube SRT caption tracks. Keep this function separate.
- `channels/aination-studio/channel.config.json` does not yet fully encode the new professional audience, hybrid format, five pillars and technical-depth rubric; the config notes that live pipeline code does not currently consume it.
- Script guide currently constrains scripts to 9–16 lines, 50–180 words (typically 110–180), DAD/TEEN dialogue and optional single-emoji board hints every 2–3 lines. This is useful for existing Shorts, but should not constrain the new storyboard representation or detailed videos.

### Active visual work
- PR #35 is open, draft, mergeable, 26 commits ahead and 0 behind at the audited snapshot; head: `4823f624e447516e74306d1337fc1ae290bb4a13`.
- It consolidates architecture/tokenization work and carries audit/playbook/caption design documents.
- PR #35 explicitly says the current RAG/token renderers are interim; persistent objects, fixed coordinates/topology, draw/reveal/update actions, stable connectors, professional multi-layer layouts and kinetic captions remain incomplete.
- PR #32 and #34 are closed/superseded; do not revive them as parallel visual-engine branches.
- PR #25 is a separate open, documentation-only transcript styling PR; its design has been copied into PR #35. Close/supersede only after confirming preservation and user approval.
- Do not merge PR #35 until actual MP4s pass visual review and the user approves.

### Separate workstreams
- PR #11/#10 growth/analytics/roadmap work and PR #23 weekly-art discovery are not part of the visual engine. Audit/rebase each independently.
- No local full test suite, dry-run MP4 render or frame-by-frame review was performed as part of this remote repository audit. Never report those as completed.
- Existing uploads remain Private pending the YouTube API audit; do not alter publishing privacy, schedules, OAuth secrets or production state as part of visual work.

## 3. Execution order and phase gates

## Phase 0 — Establish one reliable source of truth (P0)

**Goal:** prevent old plans, duplicate branches and unreviewed experiments from confusing implementation.

Tasks:
- [ ] Treat this plan plus the dated repository audit as current strategic backlog; label older October/November plan sections as historical rather than deleting history.
- [ ] Keep `PLAN.md`, `PROGRESS.md`, `CONVERSATION.md`, `AGENT_HANDOVER.md`, `docs/TODO.md` and `docs/CHANNELS_REFERENCE.md` synchronized at every meaningful milestone.
- [ ] Update `channels/aination-studio/channel.config.json` and add a professional editorial playbook: audience, promise, tone, depth, sourcing, technical accuracy, five pillars, Shorts/long-form formats and examples.
- [ ] Inventory every existing 48 Short, 8 long video and 20 custom script: retain / deepen / rewrite / combine into a series / retire. Record rationale; do not bulk-rewrite automatically.
- [ ] Define a technical episode brief: audience level, prerequisites, learning outcome, mechanism, architecture, key terms, data/control flow, trade-offs, failure modes, limitations, sources and practical takeaway.
- [ ] Define a detailed-video template: target duration, chapter structure, architecture/sequence diagrams, code/demo policy, narration pacing, captions and QC.
- [ ] Create an ordered 8–12 episode professional learning path. Suggested dependency path: tokens → embeddings → transformer/attention → inference/context → RAG → vector retrieval/reranking → tool calling/MCP → agent orchestration → evaluation/observability → security/production.
- [ ] Establish a source policy: primary technical docs/specifications/papers/vendor docs first; record version/date; distinguish fact, design choice and opinion; never invent citations or benchmarks.

**Exit gate:** user-approved editorial playbook, content inventory and first series plan. Config/playbook must agree; no mass content migration.

## Phase 1 — Visual reference and storyboard specification (P0/P1)

**Goal:** translate the supplied hand-drawn reference's *visual language* into a reusable AInation system without copying its topic or replacing AInation's existing set.

Reference behaviours to reproduce:
- Draw/reveal objects progressively rather than swapping static cards.
- Keep recurring objects and their spatial relationships visible as the explanation develops.
- Highlight, connect, transform, compare and progressively annotate.
- Use clean line work with restrained AInation accent colours and minimal readable labels.
- Make every important narration beat visibly explain the mechanism.
- Retain Dad–Teen and the existing AInation environment/branding; visual explanation is a layer within the channel's identity, not a new channel look.

Tasks:
- [ ] Write a storyboard schema/contract before expanding renderer code.
- [ ] Model scenes, stable object IDs, object types, fixed coordinates/anchors, layers/groups, graph edges/connectors, labels, style tokens, narration cues and durations.
- [ ] Model explicit actions: draw stroke, reveal, update label/state, highlight, connect, move, transform, compare, branch, fade/remove and focus.
- [ ] Keep layout/topology separate from animation state. A frame render must not recompute/reorder positions.
- [ ] Define coordinate system, safe margins, typography scale, z-order and responsive rules for 9:16 Shorts and 16:9 detailed videos.
- [ ] Define deterministic layout rules for lanes, boundaries, stores, services, queues, branches and connector routing. Support orthogonal/curved connectors and clear arrow direction.
- [ ] Add pre-render validation: unique IDs, valid references, graph connectivity, stable node order/coordinates, valid cue words/times, overlap, bounds, clipped labels and connector endpoints.
- [ ] Add a frame-to-frame structural test that detects unexpected object jumps/topology changes; use image/contact-sheet comparison as a review aid, not as a substitute for visual judgement.
- [ ] Decide which capabilities can be built with existing Skia paths/paint/text and which are genuinely missing. Do not replace Skia or introduce Manim/another renderer without a measured capability gap.
- [ ] Keep asset creation offline/free and curated; no paid generation API or per-run heavy model inference.

**Exit gate:** reviewed storyboard examples/specification and deterministic scene-layout tests before broad scene implementation.

## Phase 2 — AInation visual engine implementation (P1)

Build the reusable engine in small vertical slices:
- [ ] Implement persistent scene state and object registry.
- [ ] Implement deterministic layout/topology and connector routing.
- [ ] Implement hand-drawn path/stroke reveal and progressive object construction.
- [ ] Implement stable labels, annotations, semantic highlights, arrows and callouts.
- [ ] Implement state transitions and narration cue scheduling without destroying earlier objects.
- [ ] Implement architecture primitives: client, API/gateway, service, model, vector DB, document store, queue, external tool, security boundary, trust boundary, request/response, retrieval and data-flow connectors.
- [ ] Implement technical diagram layouts: layered architecture, sequence/swimlane, offline/online split, branching decision flow and retrieval pipeline.
- [ ] Add motion restraint: no random bouncing, arbitrary rearrangement, childish card carousel, generic check/cross or isolated decorative icons.
- [ ] Add accessibility/mobile checks: readable labels, high contrast, no overlap with Dad/Teen, no clipped text, enough dwell time.
- [ ] Preserve graceful fallback to existing boards when a script has no storyboard or a scene fails; do not silently hide repeated failures—report them in QC.

**RAG acceptance example (first):**
- [ ] Show the offline ingestion/indexing path as its own bounded flow: source documents → extraction/cleaning → chunking → embeddings → vector index/store.
- [ ] Show the online request path separately: user question → query embedding/retrieval → relevant chunks → context assembly → LLM → grounded answer with source references.
- [ ] Make the two paths meet at the retrieval/context boundary; clearly distinguish offline preparation from per-query work.
- [ ] Explain why chunking, embeddings, retrieval and context assembly exist; show at least one practical trade-off/limitation.
- [ ] Use progressive construction; retain earlier nodes while later nodes/edges appear. No one-row horizontal card strip.

**Tokenization acceptance example (second):**
- [ ] Whole word → subword split → token IDs → ordered sequence.
- [ ] Mark token IDs as illustrative unless a real tokenizer is called; never present made-up IDs as a real model's output.
- [ ] Show the original text and pieces persist together so the transformation is understandable.

**Exit gate:** deterministic tests pass; RAG and tokenization render-only MP4s inspected end-to-end; user explicitly approves visual output.

## Phase 3 — Kinetic on-screen dialogue captions (P1; parallel after schema)

**Goal:** upgrade on-screen captions, not the YouTube caption track.

Tasks:
- [ ] Implement a dedicated caption layout/render layer in `finish.py` or a clean module called by it; preserve current SRT generation in `pipeline/subtitles.py`.
- [ ] Use complementary font family/weight combinations compatible with installed/free fonts and the AInation brand.
- [ ] Group dialogue into short readable phrases; keep full sentence context available without turning the whole video into karaoke.
- [ ] Emphasize only 1–2 meaningful technical keywords per phrase using restrained accent colour plus a non-colour cue (weight, underline or capsule).
- [ ] Support optional line metadata such as `text_style`, `highlight`, `emphasis`; explicit hints take precedence, conservative deterministic selection is fallback.
- [ ] Align phrase/keyword reveals to existing word timing from `timing.json`; avoid guessed equal timing where word timings exist.
- [ ] Preserve speaker identity and avoid collisions with diagrams, character faces, logo, topic banner and CTA.
- [ ] Handle long acronyms/code terms, punctuation, wrapping, safe margins and 9:16/16:9.
- [ ] Add regression tests for missing metadata, unknown styles, unmatched words, long lines, timing boundaries, speaker changes and caption/diagram overlap.
- [ ] Render at least three distinct but consistent caption treatments in a real AInation sample.

**Exit gate:** phrase timing and readability reviewed in actual MP4; no regressions to uploaded SRT tracks.

## Phase 4 — Integrated pilot and editorial proof (P1)

- [ ] Use `scripts/what-is-rag.txt` as source only after revising it against the professional technical episode brief and sourced fact-check.
- [ ] Produce storyboard beats before implementation; map each spoken sentence to a visible action and persistent object.
- [ ] Render a 30–45 second vertical proof segment first; then render the full pilot.
- [ ] Produce tokenization as the second independent test of the same engine.
- [ ] Review first frame, every scene transition, representative midpoints, final answer/CTA, and the full playback for pacing/audio synchronization.
- [ ] Review factual correctness, labels, topology, readability, visual continuity, narration timing, captions, audio levels, safe margins and file integrity.
- [ ] Compare against the supplied reference for progressive drawing, continuity, purposeful visual actions and minimal text—not for identical topic or colour scheme.
- [ ] Record issues with timestamps and frame references; fix and rerender. No approval based only on screenshots of selected good frames.
- [ ] Only after Shorts pass, create one 16:9 detailed-video proof to validate responsive layouts and chapter/diagram density.

**Exit gate:** user watches the rendered MP4(s) and explicitly approves. PR #35 remains draft until this gate is met.

## Phase 5 — Script/content system modernization (P1/P2)

- [ ] Add a technical script schema or structured sidecar that supports storyboard cues, sources, emphasis hints and episode depth without breaking existing `scripts/*.txt`.
- [ ] Keep existing custom-script compatibility and safe validator fallbacks.
- [ ] Add source/claim mapping and technical review checklist to new scripts; old scripts can be warnings during migration.
- [ ] Add a content-depth check for definition-only scripts, unsupported claims, unexplained acronyms, missing trade-offs, missing practical takeaway and inaccurate architecture.
- [ ] Rewrite the 20 AI-concept scripts in dependency order only after inventory and sourcing; preserve useful material and version changes.
- [ ] Create a repeatable Shorts format: problem/hook → mechanism → visual walkthrough → trade-off/limitation → practical takeaway.
- [ ] Create detailed-video format: problem/context → architecture → request/data flow → implementation choices → failure modes/security → operational trade-offs → summary.
- [ ] Keep AInation English-only unless the user separately approves localization.

**Exit gate:** first professional series has fact-checked scripts, storyboards, source notes and reusable production formats.

## Phase 6 — Production reliability, cost and safety (P2)

- [ ] Review every workflow trigger, permissions, concurrency, timeout, cache/artifact retention and path filter.
- [ ] Verify dry-run skips upload, schedule/publication changes, social posting and persistent episode-state mutation on every code path.
- [ ] Keep upload privacy Private pending API audit; owner performs public/schedule action manually in Studio.
- [ ] Never change OAuth tokens/secrets, channel destination, publishing privacy or live schedules without explicit approval.
- [ ] Validate state is saved immediately after upload and failures in thumbnail/social steps cannot cause duplicate uploads; retain tests.
- [ ] Run a safe end-to-end render-only Short and long-form sample; inspect output artifacts.
- [ ] Track Actions minutes, cache/artifact storage, Kaggle and model download usage; remain within ₹0 additional recurring budget.
- [ ] Keep generated media and private analytics out of Git; never include `state.json`, tokens or secrets in bundles.
- [ ] Improve QC to report skipped scene frames and visual warnings as actionable failures/warnings, not silent success.

**Exit gate:** documented operational dry-run evidence and no unintended publish/state/cost side effects.

## Phase 7 — Growth and analytics (separate PRs/workstream, P2)

- [ ] Audit PR #11 (growth/analytics, 107 commits/35 behind in the dated audit) against current main; extract unique value before any rebase.
- [ ] Reconcile PR #10 roadmap docs with PR #11 and this strategy; remove duplicate/outdated assumptions only after preserving history.
- [ ] Audit PR #23 weekly art discovery separately; verify provenance/licences, artifact-only review mode and no automatic install/commit without approval.
- [ ] Verify current analytics OAuth and live read-only collection separately from upload OAuth; do not rotate/change upload credentials.
- [ ] Verify analytics artifacts, metadata mapping, topic/format cohorts and retention data with matched observation windows and sample sizes.
- [ ] Use analytics to inform hooks, duration, topics and series, but never let trend scoring override engineering relevance or factual accuracy.
- [ ] Keep playlist/related-video recommendations review-only until owner approves.

**Exit gate:** each growth/art PR has a separate clean integration review, CI and documented live-data validation.

## Phase 8 — Branch hygiene and steady-state (P3)

- [ ] Keep `feature/visual-storytelling-engine` as the only visual-engine implementation branch until PR #35 is resolved.
- [ ] Close/supersede PR #25 after confirming caption design is preserved in the active branch and user approves.
- [ ] Keep PR #32/#34 closed; preserve historical branches until unique commits are checked.
- [ ] Audit `feature/visual-explanation-engine` and all legacy branches for unique commits before archive/delete.
- [ ] Resolve PR #10/#11/#23 independently; never combine them with visual engine by convenience.
- [ ] After approval, merge one coherent PR; update main docs and tag/record the approved visual-engine milestone.
- [ ] Maintain a small regression suite of reference episodes (RAG, tokenization, one conceptual hand-drawn example, one caption-heavy example, one long-form example).

**Exit gate:** one documented source of truth, no lost unmerged work, clean branches, approved production baseline.

## 4. Required validation on every code milestone

1. `python -m py_compile pipeline/*.py`
2. Run all relevant unit tests and all visual planner/scene/architecture/caption tests.
3. `python pipeline/validate_episode.py` across the full episode library and validate every custom script.
4. Parse every changed workflow YAML and inspect permissions/conditions.
5. Render a real dry-run MP4 for visual changes; inspect frames and full playback.
6. Confirm no state, secrets, uploads, public scheduling or production settings were touched.
7. Update PLAN/PROGRESS/TODO/handoff/reference changelog with date, commit, tests, render evidence and outstanding issues.

## 5. Current next actions (do these in order)

1. Finalize the professional AInation editorial playbook and channel config.
2. Review the storyboard schema proposal with one RAG offline/online example and one tokenization example.
3. Implement the smallest stable storyboard vertical slice.
4. Add a render-only sample path and obtain the RAG MP4; inspect before expanding.
5. Implement captions as a separate renderer layer.
6. Re-render RAG and tokenization, obtain owner approval, then integrate/merge.
7. Move to content-series modernization and independent growth/operations workstreams.

## 6. Explicit non-goals / guardrails

- No new paid APIs, paid subscriptions, recurring services or heavy model inference per Actions run without approval.
- No redesign of Dad/Teen, AInation studio set, brand or logo as a shortcut to better visuals.
- No replacing the renderer before an evidence-based capability evaluation.
- No mass rewriting or deleting of the existing episode library before inventory.
- No automated public publishing, schedule change, OAuth/secret edit or production-state mutation as part of a visual test.
- No merging because CI is green; visual acceptance requires the user to review the actual video.
- No mixing CurioKids content, assets, characters, fonts or visual style into AInation.
