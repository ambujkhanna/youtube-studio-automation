# Agent Handover — YouTube Studio Automation

**Last updated:** 2026-12-24T14:36:00+05:30
**Repository:** https://github.com/ambujkhanna/youtube-studio-automation
**Default branch:** main
**Visibility:** Private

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


## 2026-12-12 — PR audit and radar regression fix
- Fixed `pipeline/radar.py::_ok()` to normalize incoming topic text before checking the editorial allow/block lists. This preserves the finance/news exclusions and makes direct callers case-insensitive (including `ChatGPT`).
- Validation: GitHub Actions run `48990840626` passed the full unit-test suite (28 tests) on commit `022ea93564bbdc33ded7bbac3fc958714b00708a`.
- PR #41 (`feature/aination-narration-driven-visuals`) is still open/draft; latest head is `70d6fe5ec0cf9816ffb16d1e25ead8b3105548e6`, including the 2026-12-12 main sync and updates to episode state / transcript-styling TODO. It remains 36 commits ahead and 1 behind PR #38's branch; no CI run is associated with that head SHA yet.
- Current dependency chain: PR #35 is 63 ahead / 0 behind `main`; PR #38 is 121 ahead / 30 behind PR #35; PR #41 is 36 ahead / 1 behind PR #38. PR #11 is 107 ahead / 40 behind `main` and has no fresh CI. PR #23 remains 16 ahead / 0 behind `main` with its previously passing test run.
- All PRs remain open and draft. No PR was merged, no publishing settings or schedules were changed, and no live channel state was modified by this audit.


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
