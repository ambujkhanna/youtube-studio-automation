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


## 2026-12-10 — Storyboard runtime integration

Implement the v0.1 sidecar as an opt-in renderer adapter on `feature/aination-storyboard-runtime`. Preserve the existing episode scene path when no sidecar matches. Acceptance requires schema/semantic tests, CI, a render-only RAG MP4, and full-frame phone-legibility review. Do not merge or publish before owner review.

### 2026-12-11 — Visual remediation in progress

- Implemented first-pass fixes for RAG lane alignment, node spacing, compact connector labels and mobile-oriented text sizing.
- Implemented responsive word-timed caption wrapping and restrained technical-term bold/italic emphasis in the renderer. This is separate from uploaded YouTube caption tracks.
- Added automated lane-containment, node-overlap and caption-layout tests.
- Still required before acceptance: green CI on the latest branch head, render-only RAG MP4, full-timeline/phone-size visual review, and any follow-up correction discovered in that render. Do not merge based on code/tests alone.

_Last updated: 2026-12-11T17:12:00+05:30_


### 2026-12-11 — RAG staged-storytelling implementation

- The RAG sidecar now authors six separate visual chapters rather than relying on one accumulated architecture map.
- The renderer draws a phone-oriented 2–4-card flow per chapter, with cue-based transitions and a persistent stage counter. Cue and stage contracts are covered by tests.
- Captions use larger uppercase bold type, three-word/two-line grouping, a thick dark outline, yellow active-word emphasis and technical-term bold/italic treatment.
- Latest code head `b9b2e6d7c49e98dcad6a8d3821b6efc435fc264b` passed Visual explanation engine and Growth engine CI.
- Remaining acceptance gate: run the RAG render-only workflow on that exact head; verify the log includes `storyboard visual stages: 6`; inspect all frames/scene transitions and phone crops; correct any visual defects; only then consider PR #38 ready for owner approval. Do not merge or publish before acceptance.

_Last updated: 2026-12-11T18:31:00+05:30_

## CURRENT EXECUTION PLAN — 2026-12-12

1. **RAG render acceptance — in progress:** inspect Actions run #48848866395 and confirm actual branch, exact SHA, render-only action, selected script and sidecar/stage log markers.
2. **Artifact review — scheduled:** one-time automated review was scheduled for 40 minutes after the owner's request. Retrieve the MP4 from the run without asking the user to upload it if the GitHub artifact connector supports retrieval.
3. **Full timeline/frame audit:** verify all six visual chapters; board presence from opening through transitions; no empty/blank states; correct card sequencing and visible arrowheads; no overlapping/clipped diagram labels; caption size, phrase grouping, active-word highlight, technical emphasis, timing and phone-safe margins. Use frame extraction/contact sheets plus targeted frame inspection; describe coverage honestly and do not claim manual visual inspection of every frame if sampling is used.
4. **Fix only evidenced defects:** record timestamps and reproduce defects; make focused fixes on `feature/aination-storyboard-runtime`; add regression tests and update all handoff docs.
5. **Re-render and re-review if required:** use render-only dry run; do not publish.
6. **Owner acceptance then PR decision:** PR #38 stays draft/open until the MP4 is accepted. No merge based on CI alone.

### Current verification facts
- Run #48848866395: branch `feature/aination-storyboard-runtime`, SHA `bb9b494d51f1a4beec411a0c9233e89d124886dc`, exact match to PR #38 head at time checked.
- Run event is `workflow_dispatch`.
- Submitted workflow input values were not available in the run metadata/log response at the time checked; render-only action and `scripts/what-is-rag.txt` remain expected but not yet verified.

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



## 2026-12-12 — Next execution plan: narration-driven RAG visuals

1. Keep PR #41 draft and separate from PR #38; do not merge either yet.
2. Trigger Daily AInation Short manually with `action = Dry run (render only, nothing uploaded)`, `script = scripts/what-is-rag.txt`, and the intended board style after confirming branch `feature/aination-narration-driven-visuals` and latest SHA `ace52e59e10bda004d744d63694bbe90e476913a`.
3. Download the generated MP4 artifact directly from that run.
4. Extract full-timeline frames/contact sheets and inspect transitions, cue alignment, animation motion, object hiding, board density, caption overlap, text readability and phone-safe margins.
5. Fix concrete defects, rerun CI and render again until the video demonstrates narration-synchronised animation rather than static slides.
6. Only after visual acceptance, update handoff and consider PR dependency/merge sequencing.

Current blockers: workflow dispatch is not exposed by the connected GitHub actions; an owner-triggered dry run is required. CI is green but is not a substitute for MP4 review.


## CONTROLLED PIVOT — Remotion RAG proof of concept (2026-12-12)

1. Finish and retrieve baseline run #48929263639 on `feature/aination-narration-driven-visuals`; verify actual SHA, action/script inputs and artifact before judging it. It was still in progress at last check; do not claim completion.
2. Review baseline MP4 on the full timeline and record timestamped strengths/defects. Preserve current Python/Skia output as comparison baseline.
3. Only after baseline review, implement an isolated 15–20 second Remotion/React RAG online-retrieval scene under `experiments/remotion-rag-poc/`, branch `experiment/remotion-rag-poc`.
4. Compare identical narration/audio, 1080x1920, 24 fps and same factual sequence. Evaluate sync, explanatory clarity, actual motion, technical accuracy, mobile readability, continuity, render time, memory, artifact size and licensing.
5. Keep all existing PRs #35, #36, #37, #38 and #41 open and unmerged. No production/default-branch or publishing-workflow changes.
6. Make a renderer decision only after side-by-side MP4 evidence and owner playback.

POC specification: `experiments/remotion-rag-poc/README.md`.


## Visual-engine direction update — 2026-12-12

For complex technical architectures, use one persistent virtual canvas rather than replacing one partial diagram with another. If the full architecture cannot fit legibly on a phone screen, divide it into consecutive horizontal viewport regions and animate a smooth camera pan across the same canvas. Previously revealed nodes and connectors remain in the diagram; they may move outside the current viewport but must not be deleted. Avoid stage cards as a substitute for the actual architecture.

RAG is the acceptance case: offline indexing → online retrieval → grounded answer generation. The horizontal pan must be cue-synchronized, connector paths must remain continuous across viewport boundaries, and no label/arrow may overlap or clip. Do not promote this renderer change until tests and a newly rendered dry-run MP4 pass owner review.
