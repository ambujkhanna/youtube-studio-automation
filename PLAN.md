# Project Plan — YouTube Studio Automation

**Last updated:** 2026-12-13T18:50:00+05:30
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


## 2026-12-12 — PR audit and radar regression fix
- Fixed `pipeline/radar.py::_ok()` to normalize incoming topic text before checking the editorial allow/block lists. This preserves the finance/news exclusions and makes direct callers case-insensitive (including `ChatGPT`).
- Validation: GitHub Actions run `48990840626` passed the full unit-test suite (28 tests) on commit `022ea93564bbdc33ded7bbac3fc958714b00708a`.
- PR #41 (`feature/aination-narration-driven-visuals`) is still open/draft; latest head is `70d6fe5ec0cf9816ffb16d1e25ead8b3105548e6`, including the 2026-12-12 main sync and updates to episode state / transcript-styling TODO. It remains 36 commits ahead and 1 behind PR #38's branch; no CI run is associated with that head SHA yet.
- Current dependency chain: PR #35 is 63 ahead / 0 behind `main`; PR #38 is 121 ahead / 30 behind PR #35; PR #41 is 36 ahead / 1 behind PR #38. PR #11 is 107 ahead / 40 behind `main` and has no fresh CI. PR #23 remains 16 ahead / 0 behind `main` with its previously passing test run.
- All PRs remain open and draft. No PR was merged, no publishing settings or schedules were changed, and no live channel state was modified by this audit.


## 2026-12-13 11:30 IST — 40-day AInation technical content buffer
- Plan a 40-episode sequence using the existing `scripts/*.txt` custom-script format; do not create `episodes/<id>/episode.json` entries for this batch.
- Prioritise current AI engineering interest (agents, MCP, coding agents, multimodal and emerging WebMCP) while building evergreen technical depth in agent architecture/security, advanced RAG and inference internals.
- Every episode must teach a mechanism or trade-off and carry an episode-specific visual storyboard. Generic check/cross icons are not acceptable substitutes for the intended architecture/process diagram.
- The script batch and visual storyboard requirements are documented in `docs/CONTENT_BATCH_2026-12-13.md`.
- Parser validation, per-script fact checking, representative render-only MP4s and owner review are mandatory before merge/publish.


## 2026-12-13 — AInation technical episode batch
- Deliverable: native `episodes/ep049-.../episode.json` through `episodes/ep088-.../episode.json`, all `status: ready`.
- Queue ordering: current EP044–EP048 remain ahead; new EP049–EP088 follow in natural episode order. Never force the queue by editing `episodes/state.json`.
- Editorial sequence: MCP foundations → production agent engineering → advanced RAG/retrieval → model architecture and inference.
- Content acceptance: mechanism, concrete example, trade-off/failure mode and practical takeaway in each episode; avoid repeating old channel topics.
- Visual acceptance: use renderer-supported flow/compare scenes with narration-synced cues; verify the rendered MP4 rather than treating JSON storyboards as proof of visual quality.
- Rollout: validate JSON, render-only samples, inspect frames, then owner review and manual merge. No upload/schedule changes.


## 2026-12-13 — Native episode validation result
- Native episode batch EP049–EP088 is now in the PR branch; obsolete custom script drafts are removed.
- CI run 49075195398 passed the actual repository episode validator and the content-length/board-count checks for all 40.
- Remaining release gates: render-only samples, frame-by-frame review, scheduler dry-run verification and owner approval.


## 2026-12-13 — TTS compatibility and render validation
- Keep English spoken dialogue ASCII-safe for the current Kokoro/Chatterbox phonemizer; visual board text, emoji and display symbols remain Unicode-capable.
- The native episode validator now rejects non-ASCII dialogue and unsupported nested board structures before rendering.
- EP053 nested board data was corrected; em dashes in EP061 and EP079 spoken lines were replaced with ASCII punctuation.
- Run 49121323760 was a genuine render-only run on PR #42 head `d4895124`: EP050 rendered and passed QC, artifact `daily-short-111` was created, and no YouTube upload occurred.
- This does not constitute a full 40-episode render test. Require fresh CI plus dry-run rendering of representative MCP, agent, RAG and inference episodes before merge.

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


## AInation Studio — active delivery plan (2026-12-16)

### Current execution strategy
The owner has chosen to pause the time-consuming RAG work and close independent workstreams first. RAG is parked, not cancelled. Do not continue iterative RAG redesign until the non-RAG closure sprint is complete.

### Non-RAG closure sequence
1. **Representative technical episode validation — active next task**
   - Render-only previews: EP049 (MCP), EP059 (production-agent reliability), EP061 (coding-agent harness), EP083 (inference serving).
   - Inspect actual MP4s at phone size; check visual storytelling, board readability, caption styling/timing, audio, pacing and preserved branding.
   - EP070 hybrid retrieval is intentionally deferred because it belongs to the RAG-adjacent scope.
2. **Close common visual/caption defects**
   - Fix only defects reproduced in the non-RAG previews.
   - Re-render affected samples and record evidence.
3. **Complete PR #42 review**
   - 40 native episodes EP049–EP088; historical structural validator passed.
   - Keep PR draft and unmerged until representative MP4 review and owner approval.
4. **Review PR #11 growth/analytics separately**
   - Validate data artifacts and recommendations; no live playlist, metadata, schedule or publishing changes.
5. **Resolve PR #35 renderer integration**
   - Reconcile branch divergence and verify exact-head CI; no blind rebase or merge.
6. **Resume RAG**
   - Start from `aination-preview-78` / renderer commit `f5dc436` and prior QA notes.
   - Complete diagram readability, stage transitions, CTA, caption timing and full technical-flow acceptance with a bounded number of iterations.

### Current constraints and evidence
- PR #42 remains open/draft; latest verified head before the documentation-only updates was `0adb3bcfe0ed7131816dec24263ffb6619b2c724`.
- Ordinary `daily-short.yml` dry-run is not assumed state-neutral: it has write permission and a final state-save step. Prefer isolated artifact-only preview workflow.
- In the current tool session, GitHub workflow-run/artifact reads are available but a workflow-dispatch action is not. Do not state that renders have started until a supported dispatch has actually succeeded.
- No merge, upload, publishing, schedule, episode queue/state, credentials, OAuth, production settings or billing changes.
- Acceptance evidence must come from the actual MP4, not static JSON or CI alone.


### Render prerequisite correction (2026-12-16)
The existing isolated `aination-render-preview.yml` is not compatible with this native-episode validation: it accepts only `scripts/*.txt`, disables subtitles, and checks out only the renderer branch. The production `daily-short.yml` dry-run is also unsuitable as-is because it has write permissions and a state-save step.

Before representative renders, implement a separate read-only native-episode preview workflow. It must pin/select both content and renderer refs, accept one native episode ID, keep captions enabled, run render/QC only, avoid all secrets/publishing/state mutation, and upload a private review artifact. This workflow is the first implementation task in the non-RAG sprint. Do not claim the four sample renders have started until a run exists with the correct refs and inputs.


### Native episode preview workflow implementation (2026-12-16)
- Added `.github/workflows/aination-native-episode-preview.yml` on PR #42 branch. It defines a four-episode non-RAG matrix (EP049/EP059/EP061/EP083) for PR validation and a manual single-episode dispatch with explicit content and renderer refs.
- Security/safety design: read-only repository permission, no secrets, checkout credentials not persisted, fresh ephemeral state file, render-only dry run, no publishing/state-save step, private artifact retention 7 days, captions enabled.
- Status: implementation committed, execution not yet verified; no MP4s yet. Confirm a PR run appears and validate actual job logs/artifacts before using the workflow to close any episode task.
