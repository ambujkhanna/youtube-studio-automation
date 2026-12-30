# To-do list (owner + Claude)

**Same file in both repos.** Newest tasks first. Tick a box when done and add the date. Detailed steps are in the linked plans.

## A. Keep the code private, runs stay free (owner chose option 2, 2026-11-23)
Plan: [`docs/PRIVATE_CODE_PLAN.md`](PRIVATE_CODE_PLAN.md)
- [x] `LICENSE` "All rights reserved" notice added (2026-11-23)
- [ ] **Owner:** create private repos `curiokids-core` + `aination-core` (§3.1)
- [ ] **Owner:** copy the history into them, clone them locally (§3.2)
- [ ] **Owner:** fine-grained token (1 year) → secret `CORE_TOKEN`; variable `CORE_REPO`; secret `ARTIFACT_PASSWORD` in both public repos (§3.3–3.4)
- [ ] **Claude:** bundle A for the core repos (private logs, analytics into `data/`, issues to the core repo)
- [ ] **Claude:** bundle B for the public runner repos (workflows check out the core repo)
- [ ] **Owner:** manual test runs pass (dry run, trend dry run, radar, analytics) in both runner repos
- [ ] **Claude + owner:** empty the public repos (keep workflows, README, LICENSE), delete old run logs
- [ ] **Owner:** one full day of scheduled runs OK

## B. Pinterest for The CurioKids Club (owner, 2026-11-23)
Plan: [`docs/PINTEREST_PLAN.md`](PINTEREST_PLAN.md)
- [ ] **Owner:** Pinterest Business account, claim the YouTube channel, 3–5 boards (§1.1–1.3)
- [ ] **Owner:** developer app (App ID + secret), request Standard access (§1.4–1.5)
- [ ] **Claude:** one-time login helper → **owner** saves `PINTEREST_REFRESH_TOKEN` + app secrets (§3)
- [ ] **Claude:** `pinterest_post.py`, wiring in `daily.py` + workflows, tests, docs (§4)
- [ ] **Owner:** backfill test "Post 3 old videos to Pinterest"; then `PINTEREST=on` after Standard access (§5)

## C. Open from earlier
- [ ] **Owner:** first weekly art run by hand (kids repo), tick `HF_TOKEN` on the Kaggle kernel after the first try (`docs/AUTOMATION_KAGGLE.md` §0); then `ART_WEEKLY=on`
- [ ] **Owner:** look at "Audience by country" in the next analytics brief, then decide on Spanish (`ES_SHORTS`) and any other language
- [ ] **Owner:** daily: make API uploads public in YouTube Studio until Google approves the API audit

- [ ] **Owner:** remove obsolete remote branches identified in `docs/BRANCH_CLEANUP_AUDIT_2026-12-05.md` after review; preserve branches with open PRs or unique unmerged commits.
- [ ] **Owner:** after reviewing PR #23, run `Weekly art run` from branch `fix/aination-weekly-art-discovery-2026-12` with `Review first (Artifacts only)`; inspect request counts and generated artifacts. Do not select `Install and commit`.

- [ ] Old branch `feature/modern-visual-engine` (kids): archive tag + delete, or keep
- [ ] Old branches still on GitHub (both repos): `feat/growth-unmapped-review`, `feat/youtube-growth-engine`, `fix/analytics-push-paths` (+ AInation `fix/episode-id-case-insensitive`): delete (all merged)


## E. Shared channel growth audit (2026-11-25)
Plan and audit: [`docs/GROWTH_ROADMAP.md`](GROWTH_ROADMAP.md) · [`docs/GROWTH_AUDIT_2026-11-25.md`](GROWTH_AUDIT_2026-11-25.md)

- [x] Create a fresh growth branch from current `main` in both repos and sync latest `main` history; neither feature branch is behind.
- [x] Implement strict channel-fit topic filtering, review-only playlist suggestions and regression tests.
- [x] Implement country/language reports with engaged views, subscriber metrics, returned-row share denominator and custom-English grouping.
- [x] Implement topic-level performance by channel taxonomy and format, including engaged views, average viewed and subscriber conversion; unmatched titles stay manual review.
- [x] Implement primary-language market reports from actual channel country data; CurioKids retains English/Hindi/Spanish, India is Hindi-only (no Tamil/Telugu/Bengali), and AInation remains English-only.
- [x] Generate conservative Short-to-long Related Video candidates using title/topic similarity and same-language matching; candidates are review-only and never update YouTube automatically.
- [x] Implement publish timestamp persistence, 7/14/28-day age-matched cohorts for top 20 videos and bounded retention curves for top 10 videos.
- [x] Implement YouTube Reporting API Reach Basic collector, per-video CTR summary and long-form packaging integration. **Blocked pending owner action:** enable YouTube Reporting API in Google Cloud project 702229494667 (current response: HTTP 403 SERVICE_DISABLED).
- [x] Generate and inspect latest analytics artifacts: CurioKids run 45659908250; AInation run 45659918354. Both include country reports, market opportunities, topic performance, age cohorts, retention curves, related-video candidates and review-only playlist plans.
- [x] Verify playlist suggestions: CurioKids 66 assignments / 2 manual topic reviews; AInation 79 / 1.
- [x] Latest growth/analytics unit tests passed after related-video language guard: CurioKids run 45659932438; AInation run 45659941356.
- [x] Editorially triaged Related Video candidates; same-lesson recommendations and weaker matches are recorded in the 2026-11-30 follow-up below. No live links were changed.
- [x] Audited playlist suggestions (CurioKids: 66 assignments / 2 manual reviews; AInation: 79 / 1) and found two brand-name false positives. Regression guards are in place; regenerate the old CSV before any playlist action.
- [ ] **Owner validation:** verify state-file publish dates against actual YouTube publish dates for the top videos before relying on age-cohort comparisons.
- [ ] **Owner review:** check both Instagram bios, channel links and link-in-bio CTAs against the current channel promises; no profile changes have been made.
- [ ] **Editorial experiment:** plan a controlled first-frame/hook test for each channel and review retention after a comparable cohort; no scripts or published videos have been modified.
- [ ] **Owner validation:** run CurioKids Daily Short with the explicit `Dry run (render only, nothing uploaded)` action and visually inspect English/Hindi/Spanish thumbnail language badges.
- [ ] **Owner validation:** run AInation Daily Short using `Trend Short dry run (auto topic)` (explicit dry-run path; no upload) or select a current unpublished test script. EP020 is already uploaded and is no longer a suitable pending-episode target.

**Guardrails:** no upload-token changes, no publishing/visibility/schedule changes, no live playlist or metadata edits, and no automatic script changes.


## 2026-11-27 — Branch sync and validation refresh

- [x] Synced latest `main` into this feature branch (main → feature only); feature branch is now 0 commits behind `main`.
- [x] Growth-engine unit tests passed on the post-sync commit.
- [ ] Owner render-only checks remain pending. The AInation EP020 instruction is superseded: EP020 is already uploaded; use the explicit `Trend Short dry run (auto topic)` action or an unpublished test script instead.
- [ ] Reach Basic still requires owner enablement of YouTube Reporting API in Google Cloud project 702229494667; no API settings were changed here.


## 2026-11-30 — Editorial triage and reliability follow-up

- [x] Reviewed the previous Related Video candidates. CurioKids: recommend the English Short “Where Does Rain Come From?” → “The Water Cycle: Where Rain Comes From” (same lesson). AInation: recommend “How to Spot a Deepfake” → the matching deepfake long-form video, and “Why AI Makes Things Up” → the matching AI-hallucinations long-form video. Keep “Can AI Recognise a Fake Voice?” as a weaker related-topic candidate for owner review, not an automatic match. No YouTube Related Video setting was changed.
- [x] Audited playlist suggestions and found two false positives: CurioKids “Samsung Galaxy S26 Ultra” was classified as Space & Universe; AInation “Redeem Code in Microsoft Rewards” was classified as AI Coding & Building. Added brand-phrase exclusions and regression tests to pipeline/playlist_plan.py and tests/test_playlist_plan.py.
- [x] Regenerated and inspected the review-only playlist plan in analytics run 49070833047 (artifact `youtube-analytics-111`): the Microsoft Rewards false positive is gone; unmatched titles remain in manual review. Keep Evolution vs Revolution and Children's Day videos in manual topic review unless a clear taxonomy fit is agreed.
- [ ] Owner validation: compare episode-state publish timestamps with YouTube's actual publishedAt values for the top videos. The report uses state metadata for age cohorts; do not treat cohort comparisons as definitive until reconciled.
- [ ] Owner review: inspect both Instagram bios, channel links and link-in-bio CTAs. No profile changes have been made.
- [x] Drafted a channel-specific matched-age first-frame/hook experiment plan in docs/HOOK_EXPERIMENT_PLAN_2026-11-30.md. [ ] Owner to run the experiments using new, unpublished episodes and Studio Stayed-to-watch data.
- [ ] Owner validation: run the explicit render-only workflow actions and inspect outputs. CurioKids: en, hi, es. AInation: use Trend Short dry run (auto topic) or an unpublished test script; EP020 is already uploaded.
- [ ] Owner action: enable YouTube Reporting API in Google Cloud project 702229494667. The last confirmed collector response was HTTP 403 SERVICE_DISABLED; current analytics artifacts still contain no Reach Basic thumbnail-impression/CTR rows.
- [ ] Reliability fix: review and merge the separate one-file radar syntax-fix PRs to main after checks. The feature branch already has the corrected multiline string; do not merge the growth feature PR as part of this fix.

- [x] Re-synced production episode/long-video state from main on 2026-11-30 (main → feature only). Feature branch is 0 commits behind main; CurioKids PR #19 and AInation PR #14 were merged into the feature branches only.
## D. Channel growth roadmap (approved 2026-11-25)
Plan: [`docs/GROWTH_ROADMAP.md`](GROWTH_ROADMAP.md)

### Shared foundation — both channels
- [ ] **Claude:** baseline latest successful analytics; report metric availability and video/episode metadata coverage.
- [ ] **Claude:** investigate/add eligible impressions and impressions CTR metrics; document API/report limitations.
- [ ] **Claude:** investigate/add Shorts Stayed to watch / Viewed vs. swiped away where available; do not fabricate if API access is unavailable.
- [ ] **Claude:** investigate audience-retention curve availability; document gaps if unavailable.
- [ ] **Claude:** separate Shorts and long-form comparisons and account for publication age.
- [ ] **Claude:** enrich growth brief with topic-pillar, search, retention and subscriber-conversion insights only where supported by data.
- [x] **Claude:** enforce strict channel-fit filtering across search suggestions, Google/YouTube trends, trend angles and viewer requests; reject unrelated finance/market/news/gossip and off-pillar trends. Added regression tests; CI validation pending.
- [ ] **Claude:** add advisory script/content quality checks for opening hook, first frame, purposeful visual progression, payoff and factual/editorial quality.
- [ ] **Claude:** create historical-video opportunity report; suggestions only, no automatic metadata edits.
- [ ] **Claude + owner:** validate sample reports, tests and explicit render-only dry-runs; owner reviews before any production behaviour changes.

### AInation Studio-specific tasks
- [ ] **Claude:** retain Dad–Teen format; evaluate demonstration-first openings and the 40–55-second experiment.
- [ ] **Owner:** review Instagram bio/channel link and update it to reflect practical Dad–Teen AI explainers.
- [x] **Claude:** add `pipeline/playlist_plan.py` to generate a review-only topic + language playlist assignment from published episode state; unmatched topics go to manual review and videos can appear in multiple playlists. Inventory generation and CI validation pending.
- [ ] **Owner:** review and create/approve the playlist set in YouTube Studio; no live playlist changes until owner review.
- [ ] **Claude:** identify eligible Shorts ↔ tutorial/project matches for Related Video recommendations; owner applies links in Studio.
- [ ] **Claude:** keep multilingual expansion out of scope unless the owner later requests it.

**Guardrails:** no publishing/visibility/schedule changes, no upload-token changes, no paid SEO dependency, no automatic script/title/thumbnail edits. Respect Made for Kids feature restrictions on CurioKids.

## D. More expressive on-screen transcript styling (shared, 2026-12-05)
Reference: owner-provided Un invest Instagram Reel screenshots.
- [ ] **Claude:** design and implement a reusable, topic-aware transcript styling system in both channels: mix complementary font styles, emphasize important keywords with colour/highlight treatments, and reveal or accent phrase-level text in sync with dialogue.
- [ ] Preserve channel-specific branding, character identity, readability, safe margins, and subtitle timing; provide sensible automatic styling when scripts contain no explicit emphasis hints.
- [ ] Add optional script-level emphasis/style hints without making them mandatory; validate fallback behaviour for existing scripts.
- [ ] Render and review dry-run examples from both channels before enabling the new treatment by default.



## 2026-12-12 — PR audit and radar regression fix
- Fixed `pipeline/radar.py::_ok()` to normalize incoming topic text before checking the editorial allow/block lists. This preserves the finance/news exclusions and makes direct callers case-insensitive (including `ChatGPT`).
- Validation: GitHub Actions run `48990840626` passed the full unit-test suite (28 tests) on commit `022ea93564bbdc33ded7bbac3fc958714b00708a`.
- PR #41 (`feature/aination-narration-driven-visuals`) is still open/draft; latest head is `70d6fe5ec0cf9816ffb16d1e25ead8b3105548e6`, including the 2026-12-12 main sync and updates to episode state / transcript-styling TODO. It remains 36 commits ahead and 1 behind PR #38's branch; no CI run is associated with that head SHA yet.
- Current dependency chain: PR #35 is 63 ahead / 0 behind `main`; PR #38 is 121 ahead / 30 behind PR #35; PR #41 is 36 ahead / 1 behind PR #38. PR #11 is 107 ahead / 40 behind `main` and has no fresh CI. PR #23 remains 16 ahead / 0 behind `main` with its previously passing test run.
- All PRs remain open and draft. No PR was merged, no publishing settings or schedules were changed, and no live channel state was modified by this audit.


## F. PR #11 conflict-resolution follow-up (2026-12-13)
- [x] Repair `pipeline/playlist_plan.py` so the brand-phrase exclusions are not overridden by duplicate keyword matching.
- [x] Repair the malformed step name in `.github/workflows/youtube-analytics.yml`.
- [x] Verify `pipeline/radar.py` retains both sides of the agreed merge: pricing exclusion, direct-input normalization, strict channel-fit filtering and Shorts-first sorting.
- [x] Verify fresh CI on the repair code commit `b531ef69bcc3bbfd143767b0b0dc5a10784b911f`: GitHub Actions run 49070833047 passed the unit-test and read-only analytics workflow.
- [x] Regenerate and inspect the review-only playlist plan (artifact `youtube-analytics-111`): 133 assignments / 56 unique titles / 4 manual topic reviews; Microsoft Rewards no longer receives the AI Coding & Building topic.

- [ ] Keep PR #11 open and unmerged pending owner review.
## 2026-12-13 11:30 IST — 40-episode AInation technical batch
- [x] Draft 40 new custom scripts in `scripts/tech-01-*.txt` through `scripts/tech-40-*.txt` on `content/aination-40-technical-episodes`.
- [x] Add trend rationale, per-episode visual direction and source register: `docs/CONTENT_BATCH_2026-12-13.md`.
- [x] Static format audit of all 40 scripts (line count, spoken-word range, title length, cue count and line length).\n- [ ] Run the repository's actual `pipeline/script2episode.py --check` parser against all 40 scripts and fix every reported issue.
- [ ] Fact-check all technical explanations and refresh time-sensitive WebMCP/model support claims before render.
- [ ] Render-only samples for MCP, agent, RAG and inference episodes; inspect actual MP4 frames for real diagrams/process visuals.
- [ ] Owner reviews the 40-day sequence and representative videos; no merge or publishing until approval.


## 2026-12-13 — Additional script-format check
- [x] Confirmed all 40 opening boards use the custom converter's supported ASCII `->` delimiter.
- [ ] Run `python pipeline/script2episode.py scripts/tech-*.txt --check` one file at a time in a local checkout or CI; the CLI accepts one script path per invocation.


## 2026-12-13 — PR #42 handoff
- [ ] Review draft PR #42: https://github.com/ambujkhanna/youtube-studio-automation/pull/42
- [ ] Run the actual custom-script parser on all 40 files (one invocation per file).
- [ ] Fact-check technical details, especially evolving WebMCP support/status and model/inference claims.
- [ ] Render samples in dry-run mode and inspect actual video visuals before approval.
- [ ] Keep PR #42 draft; owner review required before merge.


## 2026-12-13 — Native technical episodes EP049–EP088
- [x] Create 40 native `episode.json` files with `status: ready`.
- [x] Keep EP044–EP048 untouched and leave production state unchanged.
- [x] Perform static content/scene/cue audit.
- [ ] Delete 40 obsolete custom-script draft files from PR branch.
- [x] Run actual `pipeline/validate_episode.py` for EP049–EP088 (fresh pass: run #49128860812, all 40 OK).
- [ ] Render-only: EP049 MCP, EP061 coding-agent harness, EP070 hybrid RAG, EP083 inference serving.
- [ ] Inspect MP4 frames, narration sync, caption layout and phone readability.
- [ ] Verify scheduler selection and workflow parameters; no publishing during tests.
- [ ] Owner approves PR #42 before manual merge.


## 2026-12-13 — CI validation passed
- [x] Delete obsolete custom-script drafts from the PR branch.
- [x] Run actual Python validator for EP049–EP088: CI run 49075195398 passed, all 40 files OK.
- [ ] Render-only: EP049 MCP, EP061 coding-agent harness, EP070 hybrid RAG, EP083 inference serving.
- [ ] Inspect MP4 frames, narration sync, caption layout and phone readability.
- [ ] Verify scheduler selection in a safe dry run; do not upload or publish.
- [ ] Owner approves PR #42 before manual merge.


## 2026-12-13 — Render and TTS safety audit
- [x] Confirm run 49121323760 used `Dry run (render only, nothing uploaded)`.
- [x] Render EP050 and confirm automated QC passed; artifact `daily-short-111` available.
- [x] Confirm no YouTube upload; workflow recorded EP050 as rendered/dry-run only.
- [x] Fix duplicate nested `board.board` object in EP053.
- [x] Remove em dashes from spoken dialogue in EP061 and EP079.
- [x] Add validator guards for non-ASCII spoken text and nested board objects.
- [x] Confirm fresh PR CI passes with the new guards (run #49128860812).
- [ ] Render updated EP049–EP052 plus EP061, EP070 and EP083; inspect MP4s at phone size. The old EP050 render predates the rewrite.
- [ ] Keep PR #42 draft until owner reviews representative outputs.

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

## Kaggle asset-generation investigation — 2026-12-13
- [ ] **Claude:** investigate why the Kaggle GPU workflow did not receive/select the newly created AInation episodes and therefore generated no new graphics/assets. Trace episode discovery, branch/ref checkout, input manifest/queue, eligibility filters, and handoff to the asset-generation step; compare expected episodes with actual workflow logs and outputs.
- [ ] **Claude:** validate the fix with a fresh safe Kaggle run and confirm the intended episode IDs reach the generator and produce inspectable asset artifacts; do not assume a successful workflow means graphics were generated.
- Reference run: [Weekly art run (Kaggle GPU) #49123290120](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/49123290120) — completed successfully on `content/aination-40-technical-episodes` (`a54cf727223828549c3d7125f23ac925142cbf15`), but owner reports no new graphics were generated.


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


## 2026-12-25T15:49:00+05:30 — Next growth task: watch time + search discovery (AInation)
Plan: [docs/GROWTH_ROADMAP.md](GROWTH_ROADMAP.md), section “Watch-time, search discovery and channel-growth expansion”.
- [ ] **Next task:** audit current script generation/template and choose one unpublished AInation pilot (MCP is a suitable example); do not rewrite or publish existing episodes without review.
- [ ] Build a search-intent cluster with beginner, why/use, benefits/trade-offs, how-to, comparison and practical queries. For MCP include natural answers to “What is MCP?”, “Why use MCP?”, “Is MCP beneficial?”, “MCP for beginners”, “MCP server with AI” and “MCP vs API/function calling”.
- [ ] Implement an advisory script checklist for B.O.R.E., H.V.C., P.A.S. (when suitable), natural seamless loops, first-frame promise, payoff, value density and one CTA.
- [ ] Add title/thumbnail-first packaging review and narration-to-visual beat plan; validate the 3-second silent test and purposeful visual/pattern changes.
- [ ] Add mobile caption/audio/pacing review and remove dead air, repeated definitions and stale visuals.
- [ ] Add a review-only distribution checklist for YouTube, Instagram and Facebook; clean watermark-free exports and native platform adaptation.
- [ ] Extend analytics/growth brief with format- and age-matched retention/CTR/search/subscriber insights only where the source metrics are available; keep Studio-only metrics explicitly labelled.
- [ ] Run a controlled pilot and record baseline, hypothesis, sample size, observation window and outcome before generalizing.
- [ ] Update progress and handoff at each milestone. No publishing, schedule, metadata, credentials or live channel changes without approval.


## 2026-12-29T23:53:00+05:30 — AInation visual acceptance checkpoint

- [x] Add isolated 16:9 RAG evidence preview workflow on PR #35 branch, render-only with private artifact output and 1920x1080/audio assertions.
- [x] Long-form caption and case-study context regression tests pass in run 52579129218.
- [ ] Inspect 16:9 MP4 and caption safe margins at full resolution; latest run 52579185701 queued after workflow correction.
- [ ] Fix any measured 16:9 layout/caption clipping found in output.
- [ ] Verify case-study stage transitions and caption/audio timing on the same rendered asset.
- [ ] Genuine Remotion-vs-Python comparison remains open: current repo has Motion Canvas only, and its demo is silent/hard-coded, not Remotion or narration-synchronized.
- [ ] Consolidate final vertical/16:9 artifacts and owner review package.


## 2026-12-30T00:02:00+05:30 — AInation Remotion comparison status correction

- [x] Implement a separate Remotion composition for the same evidence-led RAG script.
- [x] Wire it to the Python pipeline's generated episode JSON, timing.json and mix.wav; no synthetic narration or silent demo.
- [x] Add a render-only workflow to create Python 16:9 and Remotion 16:9 outputs and compare resolution/audio/duration.
- [ ] Confirm exact-head workflow run 52579908719 succeeds.
- [ ] Inspect both rendered MP4s and record visual differences, timing, legibility and defects.
- [ ] Decide whether the Remotion direction is worth further work; no production adoption until visual acceptance and Remotion license eligibility are confirmed.

Remotion project is evaluation-only under the proprietary Remotion license. Ongoing automated use may require a Company License depending on organization/team eligibility. No paid license or cloud rendering has been activated.


## 2026-12-30T00:15:00+05:30 — RAG visual scope clarification

The older checklist item to fix the dense RAG architecture diagram's overlap/clipping is **superseded** by the owner's 2026-12-13 direction: use the evidence-led case-study sequence (source document → question → search → selected passage → model context → cited answer → retrieval caveat), not the architecture diagram. Do not spend more time polishing the superseded diagram. The active layout gate is the current evidence-led case-study output at both portrait and 16:9 sizes, including caption/board safe areas and narration-synchronized transitions.


## 2026-12-30T00:25:00+05:30 — AInation feedback implementation checkpoint

- [x] Increase Dad Kokoro narration speed (1.12 full / 1.14 short) and enforce a floor after episode voice overrides.
- [x] Add regression tests for Dad speed floors and preserve faster explicit overrides.
- [x] Add stronger 2.5D background prop shading: contact shadows, cool/warm floor bounce, leaf/pot/clock/lamp gradients and specular details.
- [x] Add "TODAY'S QUESTION" label above the opening headline.
- [ ] Validate exact-head tests and inspect 16:9 MP4 + Remotion comparison.
- [ ] Decide PR #35 integration approach: its branch is 630 commits ahead and 333 behind main; do not merge/rebase blindly.


## 2026-12-30T00:31:00+05:30 — latest AInation render status

- [x] Dad speed floor and tests; 2.5D background prop shading; headline kicker.
- [ ] Latest 16:9 Python + Remotion workflow run 52581249991 must complete on head `99db9629cda5d6ad720027e7c56c5c46d19f50fd`.
- [ ] Inspect both MP4s and verify same audio/timing, duration, captions and stage transitions.
- [ ] Review final PR #35 mergeability; it remains highly diverged from main and must not be merged blindly.


## 2026-12-30T00:40:00+05:30 — RAG script discovery and duration

- [x] Add beginner-friendly "what is RAG", "why use RAG", "RAG for beginners" and "RAG benefits" wording to the spoken explanation and metadata.
- [x] Keep the seven evidence-led visual stages and add enough useful explanation to target the 90-second minimum.
- [x] Add regression tests for search-intent coverage and 90–170 second estimated runtime.
- [ ] Confirm the new 16:9 Python + Remotion workflow passes QC and that the final video duration is within the allowed range.


## 2026-12-29T23:39:00+05:30 — timestamp correction

The latest TODO checkpoints stamped `2026-12-30T00:xx+05:30` were dated one day too late. Their content is valid; treat their local timestamp as 2026-12-29T23:39+05:30 instead.


## 2026-12-29T23:55:00+05:30 — AInation render inspection and headline correction

- Inspected both latest artifacts from run 52581803226 (16:9 Python baseline + Remotion) and run 52581743957 (vertical Python preview). All outputs are H.264/AAC with audio; 16:9 outputs are 1920×1080 and ~101.8s, vertical output is 1080×1920 and ~105.3s. The 16:9 Python render, Remotion render and vertical preview all completed successfully.
- The Remotion comparison is a clearly differentiated dark, narration-synchronized evidence-led design with source → question → search → context → answer → caveat stages and matching captions/audio. It is evaluation-only, not a production renderer replacement.
- Manual frame inspection found the new "TODAY'S QUESTION" label overlapped the second line of the 16:9 headline. Moved the widescreen label to the top safe area (20px); vertical label position remains unchanged. A final exact-head rerender is required to verify the overlap is gone.
- The legacy Python visual treatment remains intentionally included as the baseline comparison; the Remotion version is the visibly different candidate. No production default or publishing workflow changed.


## 2026-12-29T23:59:00+05:30 — final AInation headline-safe rerenders

- Moved the "TODAY'S QUESTION" kicker to the top safe area for 16:9 only; vertical positioning is unchanged. The prior 16:9 frame inspection showed the kicker overlapped the second line of the long hook, so this rerender specifically verifies that correction.
- Exact-head rerenders are active on commit `a5ec33220915411b90682abd31337825c397f898`: [16:9 Python + Remotion comparison run 52585575427](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/52585575427) and [vertical preview run 52585575445](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/52585575445). Regression and visual-engine checks passed on this head; rendering is in progress.


## 2026-12-30T00:10:00+05:30 — AInation final preview artifacts available

- Final 16:9 Python + Remotion comparison run [52585575427](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/52585575427) passed all checks on head `a5ec33220915411b90682abd31337825c397f898`; private review artifact [18170714364](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/52585575427/artifacts/18170714364). Python 16:9 and Remotion 16:9 outputs both verified 1920×1080 with audio; Remotion typecheck/render and duration verification passed.
- Final vertical Python preview run [52585575445](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/52585575445) passed; artifact [18171869951](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/52585575445/artifacts/18171869951). Frame inspection confirms the headline kicker no longer overlaps the title.
- The RAG script now produces ~101.8s 16:9 and ~105.3s vertical outputs; Dad speed floor and search-intent tests passed. No publishing.


## 2026-12-30T18:28:00+05:30 — remaining AInation work (not yet complete)

- [ ] Inspect 16:9 Python/Remotion artifact from run 52596642954; diagnose why actual duration is 70.9s despite script duration estimate.
- [ ] Improve narration/content/beat pacing naturally to pass the 90s minimum; do not pad with dead air or weaken QC.
- [ ] Rerun Python and Remotion 16:9 outputs on identical episode JSON, timing and audio; validate duration, resolution, audio, caption safe areas and stage synchronization.
- [ ] Inspect vertical artifact 18176109939 at phone size for title/headline, caption margins, narration sync and overall polish.
- [ ] Review PR #35 branch divergence and propose safe integration/rebase strategy; keep draft/unmerged until approved.
- [ ] Compile final AInation review package; no publishing/scheduling or production renderer adoption without approval.

## 2026-12-30 — consolidated AInation completion gate

- [ ] Inspect the failed 16:9 comparison artifact and diagnose why Python output is 70.9s against the 90s gate.
- [ ] Improve narration/story beats naturally; preserve technical accuracy and avoid dead-air padding.
- [ ] Render Python and Remotion using identical episode JSON, narration and timing; compare actual MP4s, not workflow labels.
- [ ] Inspect current-head vertical preview for phone readability, caption safe margins, Dad voice speed, scene transitions, lighting/depth/background detail and narration sync; rerun after changes.
- [ ] Revalidate PR #35 feature head and review its main-branch divergence/integration strategy without destructive rebase/force-push or merge.
- [ ] Only after all internal gates pass, provide one consolidated manual-review package with direct downloadable MP4s and a short review checklist. Keep PR #35 unmerged until owner approval.


## 2026-12-30T22:00:00+05:30 — AInation validation follow-up

- [x] Identify and correct the RAG evidence narration over-budget failure (239 → 225 spoken words, retaining all seven stages).
- [x] Confirm PR #64 regression-only scope and successful engine/growth checks.
- [x] Confirm PR #11 Growth Engine tests and scheduled analytics collection passed on its current head.
- [ ] Validate new PR #35 RAG render and 16:9 duration (90–900 seconds); inspect both Python and Remotion artifacts and synchronization.
- [ ] Selectively integrate unique PR #35 changes after reviewing its 360-commit divergence; do not wholesale rebase or merge without owner approval.
- [ ] Review PR #11 unique analytics/growth files and PR #64 test-only change for merge readiness.

## 2026-12-30T22:12:00+05:30 — analytics workflow safety

- [x] Remove automatic YouTube Reporting API job-creation flag from the scheduled/push analytics workflow.
- [ ] Recheck PR #11 workflow after the change: analytics collection should remain read-only and gracefully report when no Reach Basic job exists.
- [ ] Only create a YouTube Reporting API job after explicit owner approval and a valid API request has been confirmed.


## 2026-12-30T21:56:37+05:30 — analytics refresh and PR #64 integration

- [x] Merge PR #64's test-only caption-helper import regression test into main.
- [x] Re-sync PR #11 with main after the test-only merge; branch is 0 commits behind.
- [x] Run the current PR #11 analytics workflow read-only (run 52791292476); standard Analytics API report and growth brief completed successfully.
- [x] Confirm fresh analytics artifact coverage: 53 video rows, 98.1% metadata coverage.
- [ ] Reach Basic remains unavailable because no reporting job exists. Keep job creation manual and owner-approved; do not pass `--ensure-job` from automated workflows.
- [ ] Continue PR #11 remaining cohort provenance, retention coverage, swipe-metric availability, country evidence and owner recommendation reviews.
- [ ] Keep PR #35 out of automatic rebase/merge; plan selective conflict resolution separately.


## 2026-12-30T23:30:00+05:30 — AInation single-PR consolidation and visual gates

- [x] Port PR #11's unique growth/analytics implementation, tests, workflow and supporting docs into PR #35; PR #11 is closed as superseded (not merged), with no implementation discarded.
- [x] Preserve PR #64's merged caption-helper regression test and synchronize the AInation integration branch with all three main-only commits. PR #35 is now the only open AInation PR and is mergeable with 0 commits behind main.
- [x] Consolidated Growth Engine, visual-engine, visual-planner and episode-validation checks pass. Read-only analytics run 52796666037 produced 53 video rows with 100% metadata coverage. Reach Basic remains unavailable because no reporting job exists; no job creation was attempted.
- [x] Five vertical baseline previews (EP004, EP035, EP049, EP069, EP089) rendered with audio and passed media/OCR QC; contact sheets were reviewed. These are internal QA outputs, not owner-approved final videos.
- [x] Found and corrected a widescreen two-line caption overlap with the teaching board; explicit long-form caption anchor and regression test are in PR #35.
- [ ] Inspect the rerendered 16:9 Python + Remotion artifact after the caption correction; verify 1920×1080, audio, 90–900s duration, identical timing, caption clearance and visual quality.
- [ ] Finish the exact-head baseline render matrix and combined visual QA; keep both channels' manual review package gated until CurioKids EP027 OCR issue is resolved too.
- [ ] Keep PR #35 open as the single AInation implementation PR until internal validation and owner review are complete. No publishing or production default changes.
