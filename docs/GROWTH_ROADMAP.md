# AInation Studio — channel growth roadmap

**Status:** implemented on the shared feature branch; conflict-resolution fixes passed GitHub Actions run 49070833047 and the fresh playlist artifact was inspected. Reach API enablement and render-only visual checks remain pending.  
**Updated:** 2026-11-25  
**Scope:** AInation Studio only. Multilingual expansion is not part of this plan.

## Channel promise

Practical, understandable AI explained through the established Dad–Teen format. Prioritise useful demonstrations, honest limitations, safety/privacy and workflows viewers can verify. Preserve the existing no-intro-on-Shorts decision: show the topic/problem from frame 0.

## Priority workstreams

### 1. First seconds and retention — highest priority
- Start with the concrete problem, surprising output or before/after result; avoid generic AI hype and greetings.
- Show the AI result early, then explain how it was produced and what needs human verification.
- Use screen recordings, readable captions, practical demonstrations and purposeful visual changes. Do not add cuts solely to satisfy a fixed seconds-per-shot rule.
- Keep the Dad–Teen dialogue natural and globally understandable; test concise openings and the previously discussed 40–55-second experiment as an experiment, not a permanent duration rule.
- Test a natural callback/loop only when it fits the explanation. Never sacrifice clarity for replay manipulation.

### 2. Topic pillars and search demand
- Core pillars: AI Explained; AI Tools & Practical Workflows; AI Coding/Building; AI Creativity; AI in Everyday Life; AI Safety, Privacy & Verification.
- Cover current models/tools when there is a practical audience problem or meaningful capability change.
- Prioritise evergreen questions alongside timely developments; verify current product claims, pricing, availability and limitations before scripting.
- Search trends are discovery signals, not automatic episode ideas. Every candidate must pass a strict AInation channel-fit gate: it must clearly serve one of the six AI pillars and suit the practical, understandable Dad–Teen explainer format.
- Reject unrelated finance/market news (for example, why gold prices are dropping), celebrity gossip, generic politics, unrelated gadgets and broad news stories. Do not force an AI angle onto a topic that does not naturally belong.
- Generic phone launches and gadgets are off-pillar unless there is a meaningful AI-specific capability or workflow to demonstrate.
- Use search/radar and channel performance only after channel fit is established; high search volume alone never overrides the channel promise. Label untested topic clusters as hypotheses.

### 3. Shorts-to-long-form and playlists
- Identify Shorts with matching full tutorials, demos or projects and recommend a Related Video link where eligible.
- Use two complementary playlist dimensions: **topic playlists** (AI basics, tools/workflows, coding/building, creativity, everyday AI, safety/privacy) and **language playlists** for each language actually published.
- A single video may belong to multiple playlists. Add it to its relevant topic playlist and its language playlist; use a focused series playlist as a third dimension when it helps viewers follow a learning path.
- Do not create empty language playlists for languages the channel does not publish. Keep playlist names and descriptions clear about the language of the videos.
- Build connected learning paths (beginner → practical example → deeper tutorial) where the library supports them.

### 4. Instagram discovery bridge
- Align the Instagram bio with the actual Dad–Teen AI-explainer show and practical AI content.
- Put the direct AInation YouTube channel link in the bio and use a clear link-in-bio CTA.
- Use specific links to matching tutorials or series when available; avoid vague manual-search instructions.

### 5. Historical optimisation
- Identify videos with strong retention/engaged views but weak discovery; investigate topic packaging and distribution.
- Review title/thumbnail for eligible long-form videos with meaningful impressions and weak CTR. Do not apply classic thumbnail CTR logic to Shorts-feed views.
- Identify strong search performers and create useful follow-ups rather than duplicating the same explanation.
- Review high-view/low-retention videos for weak hooks, overlong setup, unclear demos or unsupported promises.
- Require owner approval before changing published metadata; no automatic repackaging.

### 6. Trust and demonstration quality
- Show the actual tool/output where possible and disclose the model/tool/version when relevant.
- Verify claims, dates, prices, availability and privacy/security implications before publishing.
- Include limitations, failure cases and human verification; never imply AI is infallible.
- Maintain consistent Dad–Teen character presentation, readable screen content and clear before/after storytelling.

### 7. Language policy
- Keep AInation English-only. Do not introduce multilingual production or new language tracks as part of this roadmap.
- Audience reports may identify one primary language per country (for example, Hindi for India, English for the United States and Indonesian for Indonesia); these are audience insights, not production approval. Any language expansion requires a separate owner decision.
- Do not create secondary/regional-language variants by default.
- Revisit only if the owner requests it and audience evidence supports a separate decision.

## Experiments and measures

- Opening: compare Stayed to watch / Viewed vs. swiped away and early retention where available.
- Demonstration-first format: compare engaged views, average duration and average percentage viewed across similar topics and durations.
- Duration: test the 40–55-second format against comparable episodes; do not assume shorter is always better.
- Topic pillars: compare topic-level engagement and subscriber conversion only after metadata coverage is sufficient.
- Long-form packaging: use impressions CTR and watch-time context where available; avoid judging by CTR alone.

## Measurement rules (both channels)

- Establish a fresh baseline from the latest successful YouTube Analytics report before setting numerical targets.
- Compare Shorts with Shorts and long-form with long-form; compare videos at similar publication ages and report windows.
- Keep public views, engaged views, average view duration and average percentage viewed distinct. For Shorts, use **Stayed to watch / Viewed vs. swiped away** when the relevant report is available.
- Use impressions and impressions CTR for eligible long-form/discovery surfaces where YouTube reports them; do not treat CTR as a Shorts-feed metric.
- Segment by language, format, topic pillar and episode age only when the source data supports that segmentation.
- Label small samples and missing metrics. No causal claims from simple correlations; no guessed video-to-episode mappings.
- Track subscribers gained per 1,000 views, returning viewers, search traffic and (where available) traffic from Shorts to related long-form videos.
- A recommendation is advisory until a human reviews it. Never auto-rewrite scripts, titles, thumbnails, queues, schedules or publishing state.

## Shared execution phases

1. **Baseline and data quality:** refresh analytics, map videos to episodes, report coverage, identify missing dimensions and API limitations.
2. **Content intelligence:** topic pillars, search demand, channel-fit checks, historical opportunities and format/age-aware comparisons.
3. **Creative quality:** first-frame, opening hook, visual progression, explanation/payoff, ending and factual/editorial checks.
4. **Packaging and connections:** title/thumbnail review where applicable, playlists, related-video candidates and Instagram profile/link review.
5. **Validation:** unit tests, sample-data tests, read-only analytics run, report inspection and safe render-only dry-run.
6. **Measured experiments:** change one creative variable at a time where practical; compare a suitable baseline and record the result before making it a standing rule.

## Safety and scope

- Analytics remains read-only and uses the analytics-only OAuth credential. Do not touch upload credentials.
- No publishing, visibility, schedule, queue or live metadata changes are part of this roadmap.
- Do not dispatch a publishing workflow to validate growth work. Use explicitly labelled render-only/dry-run actions.
- Respect Made for Kids restrictions. Do not depend on comments, cards, end screens, notifications or viewer playlist-saving features where YouTube disables them. Channel-owned playlists may still be curated and measured where reporting permits.
- Prefer free/open tooling already in the repositories. No paid SEO service is required for this roadmap.


## Acceptance gates

- No multilingual expansion in this workstream.
- No unsupported AI claims or unverified tool/pricing statements.
- No automatic changes to published videos, episode queues, publishing schedules or channel settings.
- First deliverable is a data-quality-aware growth report; later implementation can add metrics and checks incrementally.


## Analytics implementation update — 2026-11-25

- Country reports include supported engaged-view and subscriber metrics and are grouped by published language version. The market-opportunity report ranks target countries by actual returned views and distinguishes localized-language evidence from all-language country totals.
- The owner language policy is enforced in recommendations: India = Hindi only (no Tamil, Telugu or Bengali); CurioKids retains existing English/Hindi/Spanish; AInation remains English-only.
- The analytics collector now preserves publish timestamps from episode state (scheduled publish time preferred; upload time is a fallback), produces complete 7/14/28-day age-matched cohorts for the top 20 videos, and requests audience-retention curves for the top 10 videos.
- A YouTube Reporting API Reach Basic collector captures thumbnail impressions and CTR. The workflow ensures a daily Reach Basic job exists; reports may take up to 24 hours after job creation to appear.
- CI has passed for the analytics, market-opportunity and Reach API parsing tests. Fresh artifact/runtime verification is tracked separately; render-only video checks remain owner validation tasks.


## Fresh data checkpoint — 2026-11-25

The first live feature-branch analytics artifacts were generated for 2026-10-26 to 2026-11-22. CurioKids returned 25 per-video rows (3,247 views; 1,559 engaged views); AInation returned 28 rows (1,100 views; 443 engaged views). Country reports, review-only playlist plans, retention curves and age cohorts were generated. Country metrics cover returned rows only and may be anonymized; they are not a full-global denominator. The Reach Basic Reporting API is currently disabled in the shared Google Cloud project 702229494667, so thumbnail impressions/CTR remain blocked until the owner enables that API. See the audit for the data observations and exact run links.


## Topic-level performance implementation — 2026-11-25

Growth briefs now group analytics by the channel-specific topic taxonomy and format (Shorts vs long-form), including video count, views, engaged views, engaged-view rate, weighted average viewed percentage and subscribers per 1,000 views. A video may match more than one topic; unmatched titles remain manual review and are not guessed. If Reach Basic is available, the same brief adds long-form thumbnail impressions and CTR for packaging review; Shorts-feed swipe behaviour is never inferred from CTR.


## Related Video recommendations — 2026-11-25

The growth brief now generates conservative Short-to-long-form candidates using shared title terms, matching topic tags and a same-spoken-language guard. These are advisory only. Latest artifacts contain 1 CurioKids candidate and 3 AInation candidates. The owner must confirm that each long-form video is genuinely the same lesson before adding a Related Video in Studio. No links were changed automatically.

## Remaining owner-led growth work

- Review playlist assignment previews and decide whether to create/update live playlists; the current planner is intentionally review-only.
- Validate the actual publish timestamps in episode state against YouTube before treating age-matched cohorts as authoritative.
- Review Instagram profile bios, channel links and link-in-bio CTAs; no profile mutation is automated.
- Run controlled creative experiments (opening hook/first frame/visual sequence/loop) and evaluate matched-age retention. No scripts or published assets are automatically changed.
## 2026-12-25T15:49:00+05:30 — Watch-time, search discovery and channel-growth expansion

**Objective:** make AInation easier to discover, more compelling to click, clearer to learn from, and more satisfying to watch through the end. This is a planning addition; implementation and publishing behaviour remain unchanged.

### A. Search-intent coverage (new priority)
- [ ] Build a topic-specific search-intent brief before scripting: primary query, beginner questions, problem/solution queries, comparison queries, practical use cases, misconceptions and follow-up questions. Use YouTube autocomplete/search suggestions, relevant trend/radar data, viewer questions and channel analytics where available.
- [ ] Include natural spoken and on-screen explanations for likely queries, not just metadata keywords. Example MCP cluster: “What is MCP?”, “Why do we use MCP?”, “Is MCP useful?”, “MCP for beginners”, “What is an MCP server?”, “How MCP servers work with AI”, “MCP vs APIs/function calling”, and practical setup/security questions. Adapt the cluster to each episode; do not paste every phrase into every script.
- [ ] Add a concise beginner definition before advanced detail, then explain why it matters, when it helps, trade-offs, risks and a concrete example. Keep the Dad–Teen technical identity and avoid keyword stuffing or repetitive FAQ padding.
- [ ] Generate title/description/chapters/thumbnail concepts from the actual script promise and target query. Ensure the opening and video deliver exactly what the packaging promises.

### B. Retention-first scripting framework
- [ ] Apply **B.O.R.E.**: Build Curiosity in the first spoken line and first frame; Open a Loop with a specific, truthful payoff; Reveal Slowly through escalating, logically connected beats; End Strong by closing the opening loop and stopping soon after the payoff.
- [ ] Apply **H.V.C.**: strong hook, useful value throughout, one low-friction relevant CTA. Do not let CTA interrupt the payoff.
- [ ] Use **P.A.S.** where the topic naturally starts with a pain point: state the problem, explain why it matters/common approaches fail, then demonstrate the solution. Do not force a problem where the subject is primarily explanatory.
- [ ] Use a **seamless loop** for Shorts only when the ending connects naturally and accurately to the opening; avoid artificial or misleading loops.
- [ ] Add a beat-by-beat script audit: first 1–3 seconds, curiosity gap, promised payoff, value density, examples/demos, transitions, unanswered questions, final payoff and CTA. Remove greetings, throat-clearing, repeated definitions and dead air.
- [ ] For long-form, design title and thumbnail promise before final scripting; establish the promise early, use chapters/sections that each add value, and create meaningful transitions rather than padding runtime.

### C. Visual and audio retention
- [ ] Add a narration-led visual beat/pattern-interrupt plan: purposeful change of framing, code/demo, diagram, real example, highlighted term, camera/host reaction or B-roll roughly every 3–5 seconds where the explanation supports it. This is a review heuristic, not a rigid cut quota.
- [ ] Make the visual explain the current sentence: animate data/request flow, show actual UI/code only when accurate, progressively reveal compact diagrams, and remove stale visuals when narration moves on.
- [ ] Improve mobile-first captions: readable phrase groups, active keyword emphasis, safe margins, accurate timing, technical-term wrapping and no clipped text. Keep audio clean, paced and intelligible; use sound accents sparingly and purposefully.
- [ ] Run a silent 3-second test: a viewer should understand the topic/promise from the first frame and on-screen text without audio.

### D. Packaging, distribution and session growth
- [ ] Test title/thumbnail concepts against the video's actual promise; log impressions, CTR and retention together. Do not optimize CTR by creating a misleading promise.
- [ ] Create topic clusters and series; connect Shorts to the closest useful long-form video and connect videos through relevant playlists/end screens/cards where supported. Keep recommendations review-only until owner approval.
- [ ] Prepare clean, watermark-free master exports and platform-native versions for YouTube Shorts/long-form, Instagram Reels and Facebook Reels. Respect each platform's aspect ratio, caption safe areas, title/copy conventions and native audio rules; never reuse another platform's watermark.
- [ ] Prepare a pinned-comment question or useful follow-up/resource link where comments are enabled and appropriate. For platforms/features where comments are unavailable, use an appropriate description/profile/link CTA instead.
- [ ] Build a post-publish checklist: native upload, accurate description/hashtags, relevant playlist/related video, pinned follow-up, profile link, and a scheduled 24h/7d/28d review. No auto-publishing or metadata writes are authorized by this plan.

### E. Measurement and controlled experiments
- [ ] Establish separate baselines for Shorts and long-form, segmented by topic, format, language and publication-age cohort. Capture impressions/CTR, viewed vs swiped/stayed-to-watch where Studio exposes it, average view duration, average percentage viewed, retention curve/key dips, engaged views, subscribers gained and returning viewers where available.
- [ ] Distinguish YouTube Analytics API, Reporting API and Studio-only metrics. Never infer Viewed vs Swiped Away from engaged views or invent unavailable metrics.
- [ ] Run one controlled change at a time (hook, first frame, title/thumbnail, pacing or CTA); compare matched cohorts and document hypothesis, sample size, observation window and outcome.
- [ ] Generate advisory reports for historical videos with high impressions/low CTR, strong retention/low impressions, early retention drops, search opportunities and relevant sequel/refresh ideas. Owner reviews all changes.
- [ ] Treat “70% viewed” or any generic benchmark as a hypothesis only; set channel- and format-specific targets from actual baselines, not a universal algorithm guarantee.

### F. Safety and editorial guardrails
- [ ] Keep technical claims accurate, sourced where appropriate, balanced about benefits/limitations/security, and useful to both beginners and experienced viewers.
- [ ] Avoid keyword stuffing, exaggerated claims, fake urgency, bait-and-switch hooks, artificial loops and engagement manipulation.
- [ ] Preserve AInation's professional Dad–Teen identity, technical depth and distinct visual brand. Do not copy CurioKids' characters or child-oriented style.
- [ ] No upload, schedule, visibility, OAuth/secret, queue/state, live playlist or metadata changes without explicit owner approval.

**Exit gate:** each pilot video has a search-intent brief, retention-structured script, title/thumbnail promise, beat-level visual plan, safe render-only review, post-publish measurement plan and a documented matched-cohort result.
