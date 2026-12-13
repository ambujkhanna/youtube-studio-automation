# AInation Studio — Remaining Work & Acceptance Gaps (Growth & Analytics)

**Review date:** 2026-12-13  
**Branch:** `feat/shared-growth-audit-2026-11`  
**PR:** [#11](https://github.com/ambujkhanna/youtube-studio-automation/pull/11)  
**Reviewed head:** `20f75bdc731159ae70e0cf3d58360d31d294c623`  
**Branch comparison at review:** 118 commits ahead / 0 behind `main`. PR open, draft, not merged.

## Executive status

Core analytics, topic filtering, review-only playlist planning, cohorts, retention curves and related-video candidates are implemented. A fresh analytics artifact was generated and inspected. The branch is **not fully accepted** because Reach Basic still returns HTTP 400, some cohort/country/retention evidence is thin, and owner/editorial reviews remain pending.

**CI evidence:** analytics workflow run `49070833047`; PR unit-test run `49070985798`. The analytics workflow passed because the optional Reach collector handles API errors non-fatally. A green workflow does not mean Reach Basic succeeded.

## Implemented and verified

- Radar normalizes topic input, enforces channel fit and retains off-channel finance/news exclusions.
- Playlist planner uses channel taxonomy and manual review for unmatched topics.
- Duplicate raw-keyword override was removed; Microsoft Rewards false-positive regression is corrected.
- Country/language reports, market opportunities, topic/format performance, age cohorts, retention curves and related-video candidates are generated.
- Related Video suggestions are review-only; no live links are changed.
- Fresh artifact `youtube-analytics-111` from run `49070833047` was inspected.

## Latest artifact observations

| Output | Result | Interpretation |
|---|---:|---|
| Per-video brief | 52 video rows; 1,077 views; 421 engaged views | Metadata mapping reported as 100% for these rows |
| Playlist plan | 133 assignments; 56 unique titles | 129 suggested assignments; 4 manual topic reviews |
| Related Video | 6 candidates | Owner review required |
| Age cohorts | 31 rows | 17 seven-day, 13 fourteen-day, 1 twenty-eight-day |
| Retention curves | 10 requested | 9 returned points; Children's Day returned zero |
| Country report | 90 returned views | USA 47, India 43; not a full-global denominator |
| Reach Basic | No usable rows | HTTP 400 `INVALID_ARGUMENT`; impressions/CTR absent |

Microsoft Rewards title remains for manual topic review and is no longer incorrectly assigned to “AI Coding & Building”.

## Remaining work

### P0 — Reach Basic API failure

- [ ] Identify the exact Reporting API request returning HTTP 400 `Request contains an invalid argument`.
- [ ] Log failing operation and full structured Google error details, excluding credentials.
- [ ] Verify API enablement, existing Reach Basic job, report availability and request-window parameters.
- [ ] Rerun and confirm daily rows and per-video weighted impressions/CTR appear in the artifact.
- [ ] Update status documentation only after observing the live result.

**Do not mark this fixed because CI is green.** `reach_reporting.py` catches the exception and exits 0 to keep this optional collector non-blocking. Run `49070833047` passed but logged HTTP 400 and produced no Reach rows. Older docs mention HTTP 403 `SERVICE_DISABLED`; the latest observed error is HTTP 400, so re-diagnose rather than assuming the old cause.

**Read-only nuance:** with `--ensure-job`, `find_or_create_job()` may call `jobs().create()`. Creating a Reporting API job is a configuration side effect. Documentation should distinguish report retrieval from job creation.

### P1 — Shorts swipe behaviour

- [ ] Determine whether “Stayed to watch / Viewed vs. swiped away” is available through the supported API/report path.
- [ ] If available, implement and test it with an explicit label.
- [ ] If unavailable, report it as unavailable and use YouTube Studio for manual review.

Engaged views/views is not the same metric as Stayed to watch. The desired swipe metric is not present in this artifact.

### P1 — Cohort date provenance and coverage

- [ ] Owner: compare episode-state publish timestamps with actual YouTube publish dates for representative Shorts and long-form videos.
- [ ] Include publish date and source/provenance in cohort output.
- [ ] Improve coverage of complete 7/14/28-day windows before using cohorts for decisions.
- [ ] Add long-form cohorts or explicitly report why unavailable.

Observed coverage: 31 cohort rows, all Shorts — 17 seven-day, 13 fourteen-day and one twenty-eight-day. The export does not expose `published_at` or `published_at_source`, so a reviewer cannot audit the chosen date from that file. These uneven samples are not yet a reliable experiment baseline.

### P1 — Retention completeness

- [ ] Investigate why the Children's Day video returned zero retention points.
- [ ] Distinguish “no data returned” from a genuine zero-retention result.
- [ ] Keep sample sizes and publication age visible in comparisons.

Nine of ten selected videos returned retention points; one did not.

### P1 — Country/language evidence

- [ ] Refresh over a larger suitable window and monitor country coverage.
- [ ] Keep returned-country views separate from total channel views.
- [ ] Do not infer demand for another production language from these small totals.

The report contains 90 returned views: USA 47 and India 43. English-main shows 28 US views; India has no localized Hindi evidence. AInation remains English-only under current policy. This is insufficient evidence to authorize language expansion.

### P1 — Owner review of recommendations

- [ ] Review the four manual topic-review titles: Microsoft Rewards, self-driving cars, Children's Day and AGI.
- [ ] Review suggested topic and English playlist memberships before any YouTube Studio changes.
- [ ] Review all six Short-to-long Related Video candidates; confirm they are the same lesson before applying any link.
- [ ] Keep live playlist and Related Video changes manual.

### P2 — Experiments and channel operations

- [ ] Review Instagram bio, channel link and CTA against the Dad–Teen technical-channel promise.
- [ ] Plan controlled first-frame/hook/visual-progression experiments with comparable topic, duration and publication-age groups.
- [ ] Record baseline, hypothesis, one changed variable, observation window and result.
- [ ] Treat the growth brief as directional evidence, not causal proof.

## Documentation corrections still needed on this branch

- [ ] Update `docs/GROWTH_ENGINE.md`: it is dated 18 November and says reports do not include impressions/CTR or retention curves. Retention curves are now implemented; Reach Basic collection exists but live data is unavailable due to the API error.
- [ ] Replace stale HTTP 403 `SERVICE_DISABLED` status with latest observed HTTP 400 `INVALID_ARGUMENT`, while retaining historical context if useful.
- [ ] In `docs/TODO.md`, close the stale task to regenerate `playlist_plan.csv`; the post-fix artifact was regenerated and inspected in run `49070833047`.
- [ ] Reconcile old TODO entries so completed tasks are not still shown as pending.
- [ ] Add current artifact counts, limitations and report window to the canonical growth handoff.

## Acceptance gate — do not call this branch complete until

1. Reach Basic returns usable rows, or the exact API limitation and workaround are documented with evidence.
2. Cohort dates have been reconciled against YouTube and provenance is visible.
3. Missing retention data is clearly distinguished from zero performance.
4. Shorts swipe behaviour is correctly reported or explicitly marked unavailable.
5. Playlist and Related Video suggestions are owner-reviewed before live changes.
6. Instagram/profile and controlled hook experiment decisions are recorded.
7. Growth docs and TODOs reflect the actual current implementation and artifact.

## Safety boundary

Analytics recommendations remain advisory. No PR merge, live playlist update, Related Video change, publishing change, upload credential change or schedule change is authorized by this checklist.
