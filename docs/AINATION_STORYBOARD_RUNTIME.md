# AInation storyboard runtime integration

Updated: 2026-12-11T00:55:00+05:30

The v0.1 sidecar is opt-in. Existing episode JSON and legacy board-scene rendering remain the default. A matching sidecar supplies stable object IDs, fixed authored positions, connector topology and ordered cue actions for one persistent board scene.

Runtime behavior:
- STORYBOARD=/path/to/file.json selects a sidecar explicitly; otherwise the renderer checks storyboards/<episode-slug>.json and the RAG reference sidecar.
- Sidecars are validated before rendering. Invalid sidecars fail fast rather than silently falling back.
- Line IDs are one-based (L01 maps to the first timed dialogue line); cue phrases must occur in the mapped dialogue line.
- Revealed objects persist. Connectors render only after both endpoints are visible. Relationships are never inferred from array order.
- Optional nodes and connectors use an amber treatment.
- Existing scenes remain unchanged when no sidecar matches.

Acceptance limits: fixed normalized positions, persistent nodes/connectors, cue-driven reveal, active highlighting, label updates and data packets are implemented in the adapter. show_note drawing, arbitrary route geometry, movement actions and a generalized UML editor remain out of scope. Actual MP4 review and phone-size legibility are still required.


## Renderer hardening — 2026-12-10

- Directed connector endpoints now terminate at the node rectangle edges instead of node centres, keeping arrowheads visible outside the target card.
- Data-packet markers now disappear after their 0.85-second travel animation instead of remaining parked at the destination.
- Added pure helper tests for edge anchoring and packet expiry. CI on this revision is pending.
## Renderer integration correction — 2026-12-11T00:49:00+05:30

- Review found a second integration gate after the repository-root loader fix: `episode_engine.py` only invoked the sidecar renderer when a legacy scene happened to have `type=architecture`. The generated `scripts/what-is-rag.txt` episode does not author that scene type, so a successfully loaded RAG sidecar could still be ignored.
- The renderer now treats a successfully matched episode sidecar as authoritative for that episode and renders it once across the episode timeline; episodes without a matching sidecar retain the existing scene builders.
- Fixed the episode-number prefix regex (`ep014-` etc.) and added a regression test for numbered IDs.
- This is a code-path correction only. It has not yet passed fresh CI or a new MP4 render; visual acceptance remains blocked on a supported owner-triggered dry-run.
\n- Follow-up timing review: the sidecar board now begins at the first authored cue rather than at the first frame of the episode. The generated opening title scene is retained; the persistent diagram takes over when its first reveal cue is reached. This avoids an empty two-lane board replacing the opening title.\n\n\n## Latest code validation — 2026-12-11T01:03:00+05:30\n\nThe latest code-bearing revision passed both PR workflows: 37 unit tests passed and Visual explanation engine checks passed. The workflow has not been rendered after the sidecar auto-selection and cue-start fixes. Do not treat CI as visual acceptance.\n

## Narration-driven visual storytelling — 2026-12-12

The RAG episode no longer uses the six static stage-card layouts. Its storyboard is now an event timeline tied to exact dialogue cues:

- Objects reveal at the spoken cue, with a short fade/scale entrance.
- Connectors reveal only at their authored cue; a moving data pulse travels along each newly revealed connector.
- A single active object receives visual emphasis as the explanation moves through the architecture.
- Hide-object and hide-connector actions remove obsolete detail when the narration moves from offline indexing to online retrieval and then answer generation.
- Node cards are replaced by compact vector illustrations (documents, chunk/process, embedding network, vector store, question/context bubbles, application boundary and answer output), with concise labels beneath.
- The storyboard keeps the authored positions and explicit connector topology; it does not infer edges from adjacency.
- Static visual_stages cards have been removed from the RAG sidecar.

Acceptance remains blocked until the workflow runs tests and a new MP4 is rendered. Review the output at phone resolution for actual animation, cue alignment, collisions, board/caption interference, and timing. Do not claim visual acceptance from unit tests alone.


## Continuous horizontal RAG canvas — 2026-12-12

The RAG sidecar now uses a persistent virtual canvas rather than hiding the offline diagram when online retrieval begins.

- Virtual canvas width: 5.4 normalized units; viewport width: 1.8 units.
- Three adjacent regions: offline indexing, online retrieval, and answer generation.
- Narration cues L08 ("query") and L12 ("language model") trigger eased horizontal camera pans.
- Previously revealed nodes/connectors remain in the scene graph and move off-screen only because the viewport pans. The RAG sidecar has no hide-object or hide-connector actions.
- Opening cards were removed; a simple heading appears before the first visual reveal.
- The original-question-to-application and index-to-retriever connectors use overhead routing to avoid node/heading collisions.
- Drawing is clipped to the board viewport; camera targets are validated against virtual canvas bounds.

Implementation is not visually accepted until Python syntax/unit tests pass and a new render-only MP4 confirms continuity, readable labels, no clipping/overlap, and narration-synchronized camera movement.

## Action-order invariant — 2026-12-13

Actions within each dialogue line must have unique, strictly increasing `order` values in sidecar declaration order. This matters when multiple operations share the same spoken cue timestamp (for example, a camera pan and the first object reveal). The validator now enforces this rule. The RAG sidecar assigns the pan first, then the reveal and subsequent actions. Regression coverage rejects duplicate/non-increasing order values. This is a deterministic tie-breaker; actual visual acceptance still requires a fresh render of the current continuous-pan implementation.

_Last updated: 2026-12-13T01:04:46+05:30_


## Progressive diagram construction — 2026-12-13

The persistent RAG diagram now builds visibly at each narration cue rather than appearing as static elements:
- Lane/section panels wipe on from left to right when the first node in that lane is introduced.
- Node icons and their outline treatments reveal progressively; labels type on after the visual begins, with detail text following.
- Connector paths are drawn along their actual route over a short interval; arrowheads appear only after the line reaches its destination.
- Connector labels type on after most of the connector is drawn.
- Completed elements remain visible, preserving the persistent horizontal-canvas continuity and existing narration cue timing.
- Regression tests cover drawing progress and deterministic typewriter reveal.

This is an intentional restrained build animation, not a diagram-only spectacle. Re-render and inspect at phone resolution for cue alignment, label legibility, and overlap before visual acceptance.
