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
