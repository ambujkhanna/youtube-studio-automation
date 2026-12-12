# Remotion RAG proof of concept

Status: planned / isolated experiment. No production renderer changes.

## Guardrails

- Preserve the Python/Skia implementation as the baseline.
- Do not merge or retarget PRs #35, #36, #37, #38 or #41.
- Do not modify the default branch or publishing workflows.
- No paid services, Remotion Lambda, stock subscriptions, or external AI image generation.
- Do not start the implementation render until baseline Actions run #48929263639 is complete and its artifact has been retrieved/reviewed.
- Keep all experimental files under `experiments/remotion-rag-poc/` and use a dedicated manually-triggered workflow only after the local composition and license check pass.

## Baseline under review

- Actions run: https://github.com/ambujkhanna/youtube-studio-automation/actions/runs/48929263639
- Branch: `feature/aination-narration-driven-visuals`
- Expected source SHA: `6c8685816b6e55006e13b3bd76fa65393f858fe2`
- Script: `scripts/what-is-rag.txt`
- Board style: workflow default (owner did not select `hanging`).
- Last observed state: render job still in progress; no artifact listed. Do not treat as completed or visually accepted until refreshed.

## Proof-of-concept scope

Build one 15–20 second, 9:16 scene from the existing RAG narration. Focus on the online retrieval path:

1. A user question appears as a real interface/search query.
2. The query visibly transforms into an embedding/vector representation.
3. The vector travels to a vector index; similar document chunks respond.
4. Relevant chunks are selected; irrelevant chunks fade/de-emphasize.
5. The selected context flows into an LLM/prompt and an answer begins to form.

The viewer must be able to follow the sequence with narration. Do not use a static architecture screenshot, generic floating cards, or text-only labels as a substitute for animation. Keep labels short and large enough for phone viewing. Dad/Teen can remain as a restrained picture-in-picture/host layer only if it does not compete with the technical visual.

## Technical split

- Python remains responsible for script parsing, TTS, audio and word/phrase timing.
- Remotion/React owns the experimental visual composition and deterministic frame timeline.
- Use narration timing as input data; animate by absolute frame/time, not by loose cue matching.
- FFmpeg is used only for final audio/video muxing if needed.
- No Remotion cloud renderer; render locally or on an explicitly dispatched GitHub Actions runner.

## Comparison protocol

Render the same 15–20 second narration segment in both implementations, with identical:
- voice/audio segment,
- 1080x1920 output dimensions,
- 24 fps,
- content facts and terminology,
- approximate visual duration.

Evaluate both outputs using the same rubric:

| Dimension | Pass condition |
|---|---|
| Narration sync | Each visual action corresponds to the spoken phrase; no early/late reveal |
| Concept clarity | Viewer can explain query embedding, retrieval and context selection |
| Motion | Visible transformations, data movement, selection and state changes; not merely fades |
| Technical accuracy | Correct vector-search and RAG flow; no misleading direct data path |
| Typography | Short labels, no overlap/clipping, mobile-readable |
| Composition | Clear hierarchy; technical visual is primary; host layer is secondary |
| Continuity | No blank/empty states, unexplained jumps or flicker |
| Reuse | Components/data can be reused for another technical topic |
| Performance | Record install time, render time, peak runner memory and artifact size |
| Cost/licensing | No paid service; verify current Remotion license eligibility before commercial use |

A render is not accepted merely because it compiles or passes automated tests. Require full timeline contact sheet, targeted full-resolution frame checks, automated frame-delta/edge checks, and owner playback.

## Decision gate

- If Remotion is materially better on clarity, sync, motion and mobile readability without unacceptable cost/performance/license burden, propose migration of the visual layer only.
- If not, retain Python/Skia and identify the specific visual capabilities that need a smaller focused rewrite.
- Do not rewrite TTS, episode selection, upload or analytics systems as part of this experiment.

## Licensing gate

Remotion's current official terms distinguish individuals/small teams (up to three people) from larger organizations. Confirm the actual legal entity and use case qualify for the free license before using it beyond evaluation. Do not assume the channel's solo operation automatically establishes eligibility if a company is the operator.
