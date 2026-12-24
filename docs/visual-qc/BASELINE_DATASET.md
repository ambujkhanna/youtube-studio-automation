# Phase 1 — Visual QC baseline dataset: AInation Studio

**Last updated:** 2026-12-24T17:52:17+05:30
**Task:** Phase 1 / Task 1.1 — representative episode sample  
**Status:** Candidate set selected from committed episode manifests; rendered-media acquisition and frame-level baseline inspection are not yet verified.

## Purpose and selection method

This is a fixed, reviewable sample for the upcoming visual-planning and quality-control work. Selection is based on variety of visual storytelling demands represented by the committed native episode manifests, not on performance claims. The sample spans a conversational explainer, a real-world perception/process explanation, protocol architecture, a multi-stage data pipeline, and a timely technical topic.

| Episode | Topic | Baseline archetype | Why it is included | Source manifest |
|---|---|---|---|---|
| EP004 | How Does ChatGPT Actually Work? | Foundational concept / conversational explainer | Tests whether abstract language-model concepts can be communicated with simple visual metaphors and dialogue. | `episodes/ep004-how-chatgpt-works/episode.json` |
| EP035 | How Self-Driving Cars See the Road | Real-world system / perception and process | Tests visual relevance for sensors, objects in a road scene, and a decision pipeline. | `episodes/ep035-how-self-driving-cars-see/episode.json` |
| EP049 | MCP Internals: What Host, Client and Server Actually Do | Technical architecture / component boundaries | Tests multi-component diagrams, relationships, and technical labels. | `episodes/ep049-mcp-host-client-server/episode.json` |
| EP069 | RAG Indexing: How Documents Become Searchable | Data pipeline / sequential process | Tests multi-step flows, technical terms, and information density. | `episodes/ep069-rag-ingestion-indexing-pipeline/episode.json` |
| EP089 | Rattle by Anthropic: Can a Programming Language Prove Its Own Code? | Timely technical topic / code and proof concepts | Tests abstract programming concepts, contracts, proof stages, and a current-topic narrative. | `episodes/ep089-anthropic-rattle-verified-programming-language/episode.json` |

## Coverage notes

- The committed manifests are present on the base branch and identify all five episodes as `ready`.
- The selection intentionally includes both simple and technically dense scenes.
- A person/inventor biography and a statistics-first episode are not represented in this five-episode set. Add them in a later expanded stress set if a suitable production episode and render are available; do not fabricate one.
- This document records episode-manifest selection only. It does not assert that the MP4s have been rendered, downloaded, or visually approved.

## Media and evidence inventory

| Evidence | Current verified state |
|---|---|
| Native episode JSON | Available in the repository for all five selected episodes. |
| Tracked MP4 files for this five-episode set | None identified in the repository tree at selection time. |
| EP089 isolated native preview | A separate preview workflow/PR is documented in the repository conversation; the corrected preview was pending in the latest recorded status. Do not treat an older or mismatched artifact as accepted evidence. |
| Frame captures / contact sheets | Not yet collected. |
| Audio, caption timing, safe-area and scene-relevance review | Not yet performed for this fixed sample. |

## Required capture record for each episode

When the matching render artifact becomes available, add its immutable workflow run URL, artifact name, source/content ref, renderer ref, output filename, duration, resolution, language, and capture timestamp. Record frame timestamps reviewed and defects with severity. Keep source manifests and rendered artifacts distinguishable.

## Acceptance criteria for Task 1.1

- [x] Select five distinct AInation episodes from committed manifests.
- [x] Cover multiple visual-storytelling archetypes and document coverage gaps.
- [x] Record repository-relative source paths and evidence status.
- [ ] Obtain five corresponding MP4 artifacts from the intended renderer/content revisions.
- [ ] Verify artifact-to-manifest identity, duration, resolution, and language.
- [ ] Create consistent frame/contact-sheet captures for later QC tasks.
- [ ] Record baseline observations without changing production output.

## Next action

Use isolated, render-only previews for the selected episodes. Prioritize the exact renderer/content refs and confirm that artifacts correspond to the selected manifest revisions before Task 1.1 is marked complete.


## Branch synchronization note — 2026-12-24T17:52:17+05:30

The baseline-only branch was refreshed against the latest `main` after one new main commit landed. The five-episode selection and evidence requirements are retained. Matching rendered MP4 artifacts and frame-level evidence remain outstanding; this is not visual acceptance.
