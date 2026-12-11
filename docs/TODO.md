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
- [ ] Old branch `feature/modern-visual-engine` (kids): archive tag + delete, or keep
- [ ] Old branches still on GitHub (both repos): `feat/growth-unmapped-review`, `feat/youtube-growth-engine`, `fix/analytics-push-paths` (+ AInation `fix/episode-id-case-insensitive`): delete (all merged)


## AInation professional channel + production backlog (2026-12-09)

Authoritative detailed checklist: [Repository audit and pending tasks](REPOSITORY_AUDIT_AND_PENDING_TASKS_2026-12-09.md).

- [ ] **Strategy:** update AInation config/playbook for technology professionals and hybrid Shorts + detailed technical videos.
- [ ] **Content:** audit existing 48 Shorts, 8 long videos and 20 AI-concept scripts; classify retain/deepen/series/retire.
- [ ] **Storyboard engine:** persistent scene objects, stable IDs/coordinates, fixed topology, progressive drawing and professional architecture/sequence layouts.
- [ ] **Kinetic captions:** implement expressive on-screen typography, semantic keyword highlighting and phrase-level synchronization (distinct from YouTube SRT tracks); design preserved in [TRANSCRIPT_STYLING_PLAN.md](TRANSCRIPT_STYLING_PLAN.md).
- [ ] **Acceptance:** render RAG and tokenization MP4s; inspect frame continuity, legibility, narration sync and technical correctness; owner approval before PR #35 merge.
- [ ] **Growth:** reconcile/rebase PR #11 and roadmap PR #10; validate analytics, playlist planning and reach reporting.
- [ ] **Art discovery:** rebase/review PR #23 and validate weekly-art output in artifact/review mode.
- [ ] **Operations:** audit workflow triggers, permissions, dry-run safety, publishing privacy, credentials, cost and end-to-end reliability.
- [ ] **Branch hygiene:** archive/delete superseded branches only after checking unique commits and preserving unmerged work.

## AInation — immediate RAG visual acceptance (2026-12-12)

Run under review: [Actions #48848866395](https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/48848866395). Detailed state: [repository audit](REPOSITORY_AUDIT_AND_PENDING_TASKS_2026-12-09.md), current execution plan in root `PLAN.md`.

- [x] Verify run branch and commit: `feature/aination-storyboard-runtime`, `bb9b494d51f1a4beec411a0c9233e89d124886dc`; exact match to PR #38 head at time checked.
- [x] Confirm workflow event is `workflow_dispatch`.
- [ ] **Verify actual dispatch inputs from logs:** action must be render-only dry run; script must be `scripts/what-is-rag.txt`. Run metadata did not expose these values.
- [ ] Confirm checkout log SHA and sidecar marker `aination-rag-architecture-v1`.
- [ ] Confirm `storyboard visual stages: 6` log marker and all expected render/QC completion messages.
- [ ] Retrieve the MP4 artifact directly from Actions; confirm it corresponds to the same run/commit.
- [ ] Complete full-timeline frame audit: all six stages, blank board intervals, stage transitions, card layout, arrow visibility, text clipping/overlap, captions, timing and portrait safe areas.
- [ ] Record timestamped evidence and fix any confirmed defect with regression tests.
- [ ] Re-render and repeat review if code changes are needed.
- [ ] Owner accepts final MP4; only then decide whether PR #38 is ready for review/merge. Do not merge automatically.

A one-time automated review was scheduled for 40 minutes after the owner's request. The scheduler is a reminder/review task, not proof that the artifact has already been inspected.

_Last updated: 2026-12-12T16:00:00+05:30_
