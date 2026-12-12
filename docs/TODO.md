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



## Narration-driven RAG visual acceptance (2026-12-12)

- [x] Remove static `visual_stages` card rendering for RAG.
- [x] Add cue-timed illustrated object reveals and focus highlighting.
- [x] Add hide-object/hide-connector actions for obsolete information.
- [x] Animate data pulses on newly revealed connectors.
- [x] Add tests for narration cue mapping and hide-action validation.
- [x] Pass visual-engine CI and growth unit tests on `ace52e59e10bda004d744d63694bbe90e476913a`.
- [ ] Run render-only dry run for `scripts/what-is-rag.txt` on the new branch.
- [ ] Inspect actual MP4 at phone resolution and log timestamped findings.
- [ ] Fix any visual defects and repeat render/review until accepted.
- [ ] Update PR #41 from draft only after rendered output passes review.


## Controlled renderer evaluation — 2026-12-12

- [ ] Finish baseline RAG Actions run #48929263639; confirm actual job conclusion, checkout SHA, dry-run/script/default-board inputs and artifact.
- [ ] Review baseline MP4 and record full-timeline sampling plus frame-level automated QC; do not claim exhaustive human review unless all frames are inspected.
- [ ] Build 15–20s Remotion proof of concept under `experiments/remotion-rag-poc/` only after baseline review.
- [ ] Compare identical narration, 1080x1920, 24fps and same RAG concept against Python/Skia baseline.
- [ ] Check Remotion license eligibility and ensure no paid dependency/service is introduced.
- [ ] Keep PRs #35/#36/#37/#38/#41 unmerged until owner accepts evidence.


## 2026-12-12 — Continuous horizontal RAG architecture
- [x] Replace destructive hide actions in the RAG sidecar with persistent nodes/connectors.
- [x] Add virtual-canvas coordinates, clipped viewport and eased narration-cued horizontal pans.
- [x] Arrange indexing, retrieval and generation as adjacent regions of one architecture.
- [x] Remove opening Retrieve/Generate cards; use a simple title on the continuous canvas.
- [x] Route the original-question-to-application path overhead to avoid crossing retrieval nodes.
- [ ] Run Python syntax and storyboard/visual-engine tests on the updated branch.
- [ ] Render a new scripts/what-is-rag.txt dry run with uploads disabled.
- [ ] Review the full video timeline, pan transitions and connector continuity; fix any remaining overlap/clipping.
- [ ] Compare with a true Remotion POC render separately; the prior run #48974439691 used the Python renderer.

## D. More expressive on-screen transcript styling (shared, 2026-12-05)
Reference: owner-provided Un invest Instagram Reel screenshots.
- [ ] **Claude:** design and implement a reusable, topic-aware transcript styling system in both channels: mix complementary font styles, emphasize important keywords with colour/highlight treatments, and reveal or accent phrase-level text in sync with dialogue.
- [ ] Preserve channel-specific branding, character identity, readability, safe margins, and subtitle timing; provide sensible automatic styling when scripts contain no explicit emphasis hints.
- [ ] Add optional script-level emphasis/style hints without making them mandatory; validate fallback behaviour for existing scripts.
- [ ] Render and review dry-run examples from both channels before enabling the new treatment by default.

