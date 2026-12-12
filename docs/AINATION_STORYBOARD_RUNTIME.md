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

The RAG sidecar now uses a persistent virtual canvas instead of hiding the offline diagram when online retrieval begins.

- The virtual canvas is 5.4 normalized units wide; the visible viewport is 1.8 units.
- The composition is arranged as three adjacent regions: offline indexing, online retrieval, and answer generation.
- Narration cues in L08 ("query") and L12 ("language model") trigger eased horizontal camera pans to the next region.
- Previously revealed nodes and connectors remain in the scene graph and move off-screen only because the viewport pans; the sidecar has no hide-object or hide-connector actions.
- The opening board uses a simple title, not separate Retrieve/Generate cards.
- The original-question-to-application connector uses an overhead route to avoid crossing the query embedding and retriever nodes.
- Runtime clips drawing to the board viewport and validates camera targets against virtual canvas bounds.

This is an implementation change only. Python syntax/unit tests and a new render-only MP4 are still required. Visual acceptance must verify that the previous section remains connected across the pan, no connector is clipped prematurely, all labels remain inside the board, and the pan timing follows the narration.
