# AInation storyboard contract — persistent visual scenes

**Status:** v0.1 sidecar adapter implemented on feature branch; CI passed on the prior revision, and rendered-MP4 acceptance remains pending.  
**Design goal:** make visual meaning explicit and testable before rendering. The storyboard is an independent sidecar; existing `episode.json` scripts continue to work unchanged.

## 1. Design principles

1. **Content is not animation.** Define objects, relationships and layout first; define when/how they appear separately.
2. **Stable identity.** Every object and connector has a unique ID within the storyboard. An object keeps the same identity and geometry when referenced by later actions.
3. **Topology is explicit.** Connectors reference object IDs and have a direction. Never infer relationships from array order or proximity.
4. **Persistence is default.** Once revealed, an object remains visible until an explicit update/hide/remove action. Later scenes can add to it.
5. **Narration drives actions.** Each action is tied to a line ID and, where practical, a cue phrase/word. Actions are ordered and deterministic.
6. **Layout is authored, not improvised per frame.** Objects use named lanes and normalized coordinates; renderer must not rearrange the diagram as nodes appear.
7. **Technical optionality is explicit.** Optional stages (filtering, reranking, citations) are marked optional; the renderer must not make them look mandatory.
8. **Old pipeline compatibility.** Existing `episode.json` board scenes and script formats remain valid. Sidecar is opt-in.

## 2. File location and naming

Store authored storyboards under `storyboards/<slug>.json`. The `episode_id` links to the existing episode or script package. Keep large media outside Git unless deliberately approved; storyboard references should use repository-relative asset IDs or existing icon identifiers.

## 3. Top-level contract

| Field | Type | Required | Meaning |
|---|---|---|---|
| schema_version | string | yes | Contract version, currently `0.1`. |
| storyboard_id | string | yes | Stable unique ID. |
| episode_id | string | yes | Related episode/script identifier. |
| title | string | yes | Internal storyboard title. |
| canvas | object | yes | Portrait-safe board dimensions and safe margins. |
| lanes | array | yes | Fixed named horizontal/vertical work areas. |
| objects | array | yes | Persistent visual entities with stable IDs and initial positions. |
| connectors | array | yes | Directed relationships between objects. |
| actions | array | yes | Ordered reveal/update/highlight/packet actions synchronized to dialogue. |
| validation | object | no | Semantic invariants the validator must check. |

## 4. Object contract

Each object:
- `id`: unique stable ID.
- `kind`: one of `document`, `process`, `model`, `store`, `actor`, `data`, `boundary`, `output`, `note`.
- `label`: concise visible label.
- `detail`: optional short secondary label.
- `lane`: lane ID.
- `position`: normalized `x`, `y`, `width`, `height` in 0–1 canvas coordinates. Position is fixed for the whole storyboard unless an explicit future `move` action is introduced.
- `style`: optional visual token (not arbitrary code).
- `initial_state`: normally `hidden`.

Do not place explanatory paragraphs inside nodes. Text must remain phone-readable.

## 5. Connector contract

Each connector:
- `id`: unique.
- `from` and `to`: existing object IDs.
- `label`: optional concise relationship label.
- `kind`: `data`, `control`, `reference` or `optional`.
- `lane`: lane ID or `cross_lane`.
- `initial_state`: normally `hidden`.
- `route`: optional authored routing hint (for example `straight`, `elbow`, `curve`); exact geometry is renderer-owned but endpoints must remain attached to the referenced objects.

Validation must reject unknown endpoints, duplicate IDs and accidental self-links. The renderer must not connect nodes just because they are adjacent in an array.

## 6. Action contract

Actions are ordered and refer to existing IDs:
- `id`: unique action ID.
- `line_id`: dialogue line ID in the associated episode/script mapping.
- `cue`: optional word/phrase spoken in that line; if present, it must match the spoken text.
- `type`: `reveal_object`, `reveal_connector`, `hide_object`, `hide_connector`, `highlight_object`, `highlight_connector`, `send_packet`, `update_label`, `show_note`, `pan_view`.
- `target`: object/connector ID (for `send_packet`, target is a connector ID).
- `payload`: type-specific small data. `send_packet` may use `label`; `update_label` uses `label`; `show_note` requires `text`; `pan_view` requires normalized horizontal offset `x` within `0..(virtual_width - viewport_width)`.
- `order`: integer, unique and increasing within the line.

`hide_object` and `hide_connector` explicitly remove the target from the persistent visible set; `pan_view` animates the horizontal viewport to the supplied `payload.x`. These are supported v0.1 runtime actions, not future proposals. The first version does not support arbitrary scripting, user-provided code, free-form coordinates per frame, or auto-generated graph layout.

## 7. RAG-specific invariants

The RAG storyboard must explicitly represent:
- offline ingestion/indexing lane;
- online question/retrieval/generation lane;
- a persistent vector index object built by the offline lane and read by the online retriever;
- selected retrieved context joining the user question at application/context assembly;
- an application/orchestrator boundary that executes retrieval and calls the model;
- optional filtering/reranking as optional;
- answer generation and optional source-reference output.

The model must not be depicted as directly querying the vector store unless a specific architecture being taught actually does that.

## 8. Renderer acceptance

- Same object ID has the same authored position across all frames.
- No connector appears before both endpoint objects are visible, unless deliberately drawn as an explicit boundary/ghost state.
- Connector endpoints stay attached to the referenced object anchors.
- Previously revealed objects persist across later narration beats.
- Actions occur in authored order and at the mapped dialogue cue.
- Cross-lane connectors are visible and understandable.
- Optional nodes are visually distinguished from mandatory path.
- No overlap/clipping; labels fit phone-sized portrait board.
- Renderer errors fail the visual test/report; they must not silently skip a required scene and still be treated as accepted.
- Actual MP4 review remains mandatory.

## 9. Migration strategy

1. Add sidecar support and validator without changing existing script or episode formats.
2. Render one RAG storyboard using the sidecar path.
3. Compare output against existing board renderer and inspect full MP4.
4. Only then consider extending tokenization to the same contract.
5. Keep old scenes and planner as fallback until the new path is proven.



## Implementation note — 2026-12-10

Connector geometry was hardened so directed arrows attach to node rectangle edges, and animated packet markers expire after their travel duration. These are implementation details within the v0.1 contract; a rendered MP4 is still required to validate the actual appearance.
