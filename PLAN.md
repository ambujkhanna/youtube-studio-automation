# Project Plan — YouTube Studio Automation

**Last updated:** 2026-10-30T22:42:04+05:30 (2026-10-30T17:12:04Z)
**Plan status:** Baseline agreed; detailed implementation decisions remain open.

## Guiding approach
Build one end-to-end Shorts pipeline for AImation Studio before scaling. Use modular skills and scripts that can be reused with channel-specific configuration. Keep the first version local and low-cost; add external services only to solve a demonstrated capability gap.

## Phase 0 — Foundation and decisions
- [x] Confirm three-channel concept and sequential launch.
- [x] Confirm Shorts-first approach.
- [x] Confirm English narration and global audience.
- [x] Confirm 5–7 hours/week and ₹0 additional monthly subscription budget.
- [x] Create repository and core project documentation.
- [x] Add initial AImation Studio channel configuration and setup notes.
- [ ] Finalize brand guidelines after confirming the channel's exact positioning.
- [x] Confirm Windows as the development platform.
- [ ] Confirm Windows version and hardware specifications.
- [ ] Review candidate YouTube skills and licenses before adapting material.

**Exit criteria:** Decisions and repository conventions documented; Windows target selected and hardware constraints recorded.

## Phase 1 — Channel 1 strategy and content system
- [x] Confirm broad AI/technology positioning: AI tools, agents, automation, practical demos, and technology.
- [ ] Finalize audience promise, tone, visual identity, and brand guidelines.
- [ ] Define content pillars and repeatable Short formats.
- [ ] Define idea scoring: relevance, hook, originality, evidence, production effort, series potential.
- [ ] Build a prioritized initial idea backlog.
- [ ] Define 30–60 second script and storyboard templates.
- [ ] Select and approve the first pilot topic.

**Exit criteria:** Channel playbook and approved pilot brief.

## Phase 2 — Skills and agent workflow
Design composable capabilities: trend/topic researcher; competitor and content-gap researcher; idea evaluator; Short-form script and hook writer; fact checker/source collector; visual director/storyboard writer; narration and subtitle preparer; video assembly orchestrator; quality-control reviewer; metadata and analytics assistant.

For each skill, define inputs, outputs, constraints, tools, and editorial review and automated publishing gates. Evaluate the user-provided candidate repositories:
- https://github.com/agricidaniel/claude-youtube
- https://github.com/Jakeschincariol/chatgpt-youtube-agent-skill
- https://github.com/ZeroPointRepo/youtube-skills

These are candidates, not approved dependencies. Inspect licenses, runtime compatibility, dependencies, external services, API keys, free-tier limits, and maintenance. Do not assume a skill for Claude Code, Codex, or another Agent Skills runtime executes natively inside an ordinary ChatGPT conversation.

**Exit criteria:** Minimal tested skill set that takes a topic brief to a review-ready production package.

## Phase 3 — Local production engine
Evaluate a low-cost/local toolchain:
- Python for orchestration and file management.
- FFmpeg for vertical assembly, audio mixing, transitions, and subtitles.
- Local text-to-speech where quality and licensing are acceptable.
- Reusable visual templates, screen recordings, and approved assets.
- Automated checks for dimensions, duration, audio, subtitle timing, blank frames, and output integrity.

ChatGPT subscription access does not automatically provide API access or free API credits to local scripts. Automated image/video generation may require paid APIs or local models/hardware. Treat interactive ChatGPT asset creation as assisted, not unattended, until a supported route is tested.

**Exit criteria:** A repeatable workflow produces a playable, technically validated Short from approved inputs.

## Phase 4 — Pilot Short and quality review
- [ ] Generate pilot brief, script, sources, storyboard, and asset plan.
- [ ] Produce narration and visual assets.
- [ ] Render the Short in vertical format.
- [ ] Review accuracy, originality, pacing, audio, subtitles, accessibility, and rights.
- [ ] Revise and approve final render.
- [ ] Record production time and manual intervention points.

**Exit criteria:** One publish-ready pilot and documented production run.

## Phase 5 — Publishing and analytics
- [ ] Decide whether YouTube Data API upload is needed.
- [ ] If used, implement OAuth securely and keep credentials outside Git.
- [ ] Prepare title, description, hashtags, cover strategy, and metadata.
- [ ] Require human confirmation before public upload/scheduling.
- [ ] Record publication URL and performance metrics.
- [ ] Feed analytics and qualitative review into future ideas.

**Exit criteria:** Safe publishing workflow and basic feedback loop.

## Phase 6 — Consistent Channel 1 operation
- [ ] Establish a sustainable cadence, initially aiming for about 2–3 Shorts/week once the pilot workflow is stable.
- [ ] Batch research and production to fit 5–7 hours/week.
- [ ] Review quality and analytics regularly.
- [ ] Automate stable, repeatable steps and remove bottlenecks.

**Exit criteria:** Manageable production rhythm with documented quality standards.

## Phase 7 — Expand to Channels 2 and 3
- [ ] Create channel-specific configurations and editorial guardrails.
- [ ] Adapt research/fact-checking for history and mystery.
- [ ] Design original character/story workflows for animation.
- [ ] Reuse shared production engine while keeping brands and assets distinct.
- [ ] Launch each channel after its workflow passes a pilot.

**Exit criteria:** Three distinct channel workflows on a maintainable shared foundation.

## Proposed repository structure
```text
youtube-studio-automation/
├── README.md
├── OVERALL_OBJECTIVE.md
├── PLAN.md
├── PROGRESS.md
├── CONVERSATION.md
├── channels/
│   ├── ai-in-action-lab/
│   ├── hidden-archive/
│   └── storysprout-studio/
├── skills/
│   ├── research/ ├── ideation/ ├── scripting/
│   ├── fact-check/ ├── visuals/ ├── voice/
│   ├── production/ ├── publishing/ └── analytics/
├── agents/
├── workflows/
├── scripts/
├── templates/
└── production/  # generated media should generally stay out of Git
```

## Definition of done for each Short
A video file alone is not completion. Record the topic and intended audience; approved hook and script; source references for factual claims; storyboard and asset provenance/rights; narration and subtitles; rendered video and technical QC result; human editorial approval; metadata and publishing status; and performance review when analytics are available.

## Risks and mitigations
| Risk | Mitigation |
|---|---|
| API or tool introduces recurring cost | Maintain cost/limits register; default to local/free options |
| ChatGPT thread reaches context limit | Use repository as source of truth; resume in a new chat from project docs |
| Skills are runtime-specific | Verify compatibility and adapt rather than assuming portability |
| AI output is repetitive or low-value | Require original insight, demonstrations, evidence, and review |
| Factual or copyright issues | Fact-check claims and document asset provenance |
| Automation publishes an error | Human approval gate before public publishing |
| Scope expands too early | Prove Channel 1 before reusing pipeline for others |

## Change control
Update this plan when scope, architecture, phase order, or milestones materially change. Add a timestamp whenever this file changes. Record decisions and rationale in CONVERSATION.md and reflect resulting work in PROGRESS.md.


## Target architecture and content lifecycle

The intended shared pipeline is:

`Research → Idea scoring → Script/hook → Fact check → Storyboard → Visuals/narration → Video assembly → QC → Metadata → Human approval → Publish → Analytics`

Suggested content states:
`IDEA → RESEARCHED → SELECTED → SCRIPT_DRAFT → FACT_CHECKED → STORYBOARDED → ASSETS_READY → RENDERED → QC_PASSED → HUMAN_APPROVED → PUBLISH_READY → PUBLISHED → ANALYZED`

Include explicit rework/failure states such as `NEEDS_RESEARCH`, `FACT_CHECK_FAILED`, `QC_FAILED`, and `REJECTED`. Failed or unapproved content must never advance to publishing.

### Component responsibilities

- **Channel configuration:** audience, promise, tone, language, content pillars, visual identity, voice, editorial constraints.
- **Orchestrator:** advances a content item through explicit states; records inputs, outputs, errors, and approvals.
- **Research/ideation skills:** collect sources, identify trends and gaps, score ideas without copying competitors.
- **Script/fact-check skills:** draft hooks and narration; map factual claims to sources; flag uncertainty.
- **Visual/voice skills:** scene plan, asset instructions, narration, subtitles, rights/provenance.
- **Production engine:** local assembly, captions, audio mixing, deterministic technical QC.
- **Publishing/analytics:** metadata and upload preparation; human confirmation; verified publication status and observed metrics.

### Per-Short artifact contract

Create artifacts as the item advances:
- `idea.json`: channel, topic, audience, rationale, score, status.
- `research.md`: source URLs, dates, evidence, claim/source mapping, uncertainty.
- `script.md`: hook, narration, on-screen text, target timing.
- `storyboard.md`: scenes, durations, visuals, narration, overlays, asset needs.
- `assets/`: assets and provenance/rights notes; large media local/ignored by default.
- `voice/`: narration and voice/license settings.
- `captions/`: timed subtitle files.
- `render/`: final output and render settings, normally local/ignored.
- `qc-report.md`: automated checks, editorial review, failures and fixes.
- `metadata.md`: title, description, hashtags, cover guidance, publishing state.
- `performance.md`: publication date, metric source, observation window, learnings.

### Quality and safety gates

Editorial: strong but honest hook; one clear takeaway; reliable source support; fact/theory/speculation distinguished; original work; no fabricated demonstrations, quotes, or statistics.

Production: correct vertical format; mobile-readable text; intelligible narration; accurate captions; no clipping or accidental silence; licensed music/assets; visuals support the story.

Publishing: accurate metadata; correct channel; first-pilot approval recorded; automated QC gates pass; actual publication result verified.

### Future scope (not initial commitments)

Long-form videos, localization, scheduled trend monitoring, channel dashboards, deeper analytics/experiments, thumbnail testing, multi-platform repurposing, cloud rendering, and richer multi-agent orchestration. Add these only after the Channel 1 workflow works and an observed need justifies the complexity/cost.

### Candidate skill repositories

User supplied these for evaluation, not automatic adoption:
- https://github.com/agricidaniel/claude-youtube
- https://github.com/Jakeschincariol/chatgpt-youtube-agent-skill
- https://github.com/ZeroPointRepo/youtube-skills

Inspect LICENSE, runtime compatibility, scripts/dependencies, external APIs/MCP servers, credentials, free-tier limits, privacy, and maintenance. Do not assume skills for Claude Code/Codex/other runtimes run natively in ordinary ChatGPT chat.

## Daily Shorts automation — user-requested scope extension

**Requirement recorded:** 2026-10-30T22:28:47.380+05:30 (2026-10-30T16:58:47.380Z)

The user has now explicitly requested a daily automated workflow that generates a Short, prepares its title/description/hashtags, and publishes it to YouTube. This supersedes the earlier default assumption that publishing would always require per-video manual approval. However, first-run validation and secure account authorization remain necessary.

### Target daily run
1. Select one eligible idea for Channel 1; avoid duplicate/recently used topics.
2. Research and source-check material.
3. Draft a concise original Short script and hook.
4. Fact-check claims and flag unsupported statements.
5. Create storyboard, visuals, English narration, and captions.
6. Render a vertical Short and run QC.
7. Generate title, description, relevant hashtags, and publishing metadata.
8. Publish through an authorized YouTube integration/API only if all gates pass.
9. Record the video URL, publication result, and run artifacts.
10. If any gate fails, do not publish; save the failure and notify the user.

### Automation gates and prerequisites
- Confirm daily execution time and timezone.
- Confirm which YouTube channel/account is the publishing destination and authorize it through a supported OAuth workflow.
- Select an execution host that can run persistently each day. A GitHub repository alone does not render videos; GitHub Actions or another scheduler must be configured and tested, including storage and runner constraints.
- Choose an image/video/narration path that works within the ₹0 additional recurring budget or obtain explicit approval for any cost.
- Establish a first-pilot validation run before enabling unattended daily public publishing.
- Store OAuth credentials securely, never in Git.
- Treat YouTube upload API quotas, channel permissions, Shorts classification, and current platform rules as implementation requirements to verify.

**Important capability boundary:** A scheduled ChatGPT task can trigger a recurring ChatGPT workflow, but it does not by itself guarantee that a local video renderer runs or that a YouTube upload succeeds. End-to-end daily publishing requires a working execution host, media-generation/assembly tools, and authorized YouTube upload capability.



## Daily publishing time decision — 2026-10-30T22:33:57+05:30 (2026-10-30T17:03:57Z)

The initial target is **7:00 PM IST every day** (Asia/Kolkata / Asia/Calcutta). This is a starting point, not a claim that the time is optimal. Review actual audience reach, views, retention, and engagement before changing the schedule.

Metricool is connected and one YouTube destination is available. It can schedule Shorts when supplied with an actual media file or accessible media URL and complete metadata; it does not generate the video. Verify that the connected destination is AImation Studio before first public publishing. Implement and validate the renderer, media delivery path, QC, and publishing workflow before enabling unattended daily scheduling.


## Channel 1 naming — 2026-10-30T22:36:37+05:30 (2026-10-30T17:06:37Z)

Use **AImation Studio** as the working name for Channel 1. The user confirmed a broad AI and technology channel covering AI tools, agents, automation, practical demonstrations, real-world use cases, productivity, and emerging technology. The channel is not limited to AI-generated animation. Animation can be used as a visual technique. Before finalizing branding, check YouTube channel-name/handle availability and relevant trademark conflicts.


## Confirmed channel and development environment decisions — 2026-10-30T22:37:39+05:30 (2026-10-30T17:07:39Z)

- Channel 1 working name: **AImation Studio**. Check YouTube channel name/handle availability and relevant trademark conflicts before final brand lock.
- Development target: **Windows**. Confirm Windows version, CPU, RAM, GPU, and disk space before choosing local TTS or local generative models.
- Initial publishing target: daily at **7:00 PM IST** after the end-to-end pilot and destination verification.
- The user wants daily publishing to become unattended after the first pilot succeeds. Keep strict automated QC and fail-closed behavior; do not publish failed or unverified content.
- Channel 1 editorial positioning remains practical AI/technology for now. Confirm whether the name implies a specific AI-animation niche before finalizing the channel promise.


---

## Current strategic plan — 2026-12-09T19:30:00+05:30

The initial three-channel/Shorts-only plan above is historical baseline context. The active operating scope is now two separate channel repositories, with this repository dedicated to AInation Studio. CurioKids remains in its own repository and must not be mixed into this work.

### Confirmed AInation positioning
- Primary audience: technology professionals — software/AI engineers, architects, technical leads and engineering managers.
- Format: hybrid — Shorts plus detailed technical videos.
- Promise: explain how AI systems are designed, built, integrated, secured and operated, not merely define AI terms.
- Pillars: (1) AI architecture/system design, (2) AI engineering internals, (3) building AI applications, (4) enterprise AI/security, (5) production AI engineering.
- Budget guardrail remains ₹0 additional recurring spend unless the user explicitly approves otherwise.

### New delivery priorities
1. **Editorial foundation:** professional audience promise, depth rubric, source/fact-check standard, technical episode schema, series roadmap and audit of existing episodes/scripts.
2. **Visual storytelling:** one persistent storyboard model for hand-drawn conceptual storytelling and formal professional architecture/sequence/data-flow diagrams. Stable object IDs, coordinates, layers, graph topology and connector endpoints must be independent of animation state.
3. **Kinetic dialogue captions:** separate on-screen typography layer with phrase grouping, restrained keyword emphasis, optional script hints and word-timing synchronization. This is distinct from YouTube SRT caption-track generation in `pipeline/subtitles.py`.
4. **Acceptance renders:** RAG architecture first, tokenization second; review actual portrait MP4s and frame continuity before merge.
5. **Operations and growth:** independently audit PR #11/#10 analytics/growth work and PR #23 art discovery; validate safe dry-runs and production reliability.

### Definition of done for visual work
- The diagram/storyboard preserves topology and object placement across every frame.
- Drawing/reveal actions follow narration without random reordering, layout jumps, overlap or clipped labels.
- Technical diagrams communicate correct components, boundaries, data/control flow and trade-offs.
- Captions use clear hierarchy and meaningful phrase emphasis, synchronized to spoken timing.
- Automated tests validate data/layout contracts, but a real rendered MP4 and owner review are also mandatory.
- No visual-engine PR is merged to `main` on CI alone.

Detailed task ownership, branch states and sequence are maintained in [the 2026-12-09 repository audit](docs/REPOSITORY_AUDIT_AND_PENDING_TASKS_2026-12-09.md).


---

## Active plan update — 2026-12-09 (Asia/Kolkata)

The October 2026 plan above is retained as historical foundation. The AInation editorial playbook and detailed execution roadmap are now preserved on `feature/visual-storytelling-engine` after PRs #36 and #37 were squash-merged into that integration branch.

### Current execution sequence
1. **Editorial foundation:** align the reference-only channel config and create the professional editorial playbook. Initial implementation is on `feature/aination-editorial-foundation`; content inventory and owner review remain open.
2. **Content inventory and series:** audit the existing 48 Shorts, 8 long videos and 20 custom scripts; record retain/deepen/rewrite/combine/retire recommendations. Do not bulk-rewrite.
3. **Storyboard contract:** define persistent object IDs, stable layout/topology, layers, connectors, draw/reveal/update actions and narration cues; add validation before renderer expansion.
4. **RAG vertical slice:** produce a storyboard and render-only proof using separate offline-indexing and online-retrieval paths. Preserve earlier objects and show where the paths meet.
5. **Tokenization proof:** validate the same storyboard model against whole-word → subword → illustrative IDs → sequence.
6. **Kinetic captions:** implement as a separate timed overlay; preserve YouTube SRT generation.
7. **Integrated visual review:** inspect full MP4s and obtain owner approval before PR #35 can be considered for merge.

### Guardrails
Keep Dad–Teen, AInation Studio identity and the existing environment. Free tools only; no new paid API, secrets/OAuth changes, public upload, schedule change, production-state mutation or renderer replacement without explicit approval/evidence. User merges PRs manually.


### Content audit milestone — 2026-12-09

The first inventory is recorded in `docs/AINATION_CONTENT_INVENTORY_AND_RAG_STORYBOARD_2026-12-09.md`. It covers numbered Shorts, long-form episodes and custom scripts, identifies overlap and proposes a technical learning sequence. Preserve existing content; use the dispositions as editorial recommendations, not automatic deletion/rewrite instructions.

**Next implementation gate:** fact-check and source-map the existing RAG draft, then create a persistent two-lane storyboard data contract (offline ingestion/indexing and online retrieval/generation). Add stable object IDs, fixed lane positions, connector endpoints, narration actions and topology validation before extending renderer behaviour. Render only after the storyboard contract is testable.


### Storyboard contract milestone — 2026-12-09

A v0.1 sidecar contract and RAG sample now exist at `docs/AINATION_STORYBOARD_CONTRACT_V0.1.md` and `storyboards/rag-architecture.json`. They are not yet used by the renderer. The next coding step is a validator for stable IDs, lane references, normalized geometry, connector endpoints, action ordering, cue-to-line matching and RAG invariants. Only after those tests pass should a minimal render adapter be implemented behind an opt-in path. Keep the current renderer as fallback.


## 2026-12-12 — Branch and PR reduction checkpoint

- Completed the first low-risk consolidation step on the existing `feature/visual-storytelling-engine` integration branch; no new branch was created.
- Squash-merged PR #36 (documentation-only AInation end-to-end plan) into `feature/visual-storytelling-engine`: commit `9af0f2ca9833887df47fd748d7bc5fa077a8194a`.
- Squash-merged PR #37 (AInation editorial foundation, content inventory, reference-only channel config and RAG storyboard specification) into `feature/visual-storytelling-engine`: commit `55d75ca1afec895f25b944718c0f54fdc5ce741d`.
- PRs #36 and #37 are now merged/closed. Their source branches remain on GitHub because this GitHub connection does not expose a branch-delete operation; preserve them until branch-retirement can be completed safely.
- The channel config and RAG storyboard JSON were parsed successfully. The sample contains 12 objects, 13 connectors and 25 actions. This is structural JSON validation only; it does not validate renderer compatibility or visual output.
- PR #35 remains the single root visual-engine PR to `main`, still draft. PR #38 and #41 remain nested implementation work and require actual MP4 validation. No visual PR was merged to `main`.
- `main`, production workflows, publishing settings, secrets, OAuth, upload state and schedules were not changed. No workflow was dispatched and no MP4 was rendered in this cleanup step.
- Next: audit PR #35/#38/#41 dependency and rendered-output acceptance; then separately reconcile older growth/art PRs #10/#11/#23. Do not mix those independent workstreams into the visual engine.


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
