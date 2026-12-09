# AInation storyboard runtime integration

Updated: 2026-12-10T00:00:00+05:30

The v0.1 sidecar is opt-in. Existing episode JSON and legacy board-scene rendering remain the default. A matching sidecar supplies stable object IDs, fixed authored positions, connector topology and ordered cue actions for one persistent board scene.

Runtime behavior:
- STORYBOARD=/path/to/file.json selects a sidecar explicitly; otherwise the renderer checks storyboards/<episode-slug>.json and the RAG reference sidecar.
- Sidecars are validated before rendering. Invalid sidecars fail fast rather than silently falling back.
- Line IDs are one-based (L01 maps to the first timed dialogue line); cue phrases must occur in the mapped dialogue line.
- Revealed objects persist. Connectors render only after both endpoints are visible. Relationships are never inferred from array order.
- Optional nodes and connectors use an amber treatment.
- Existing scenes remain unchanged when no sidecar matches.

Acceptance limits: fixed normalized positions, persistent nodes/connectors, cue-driven reveal, active highlighting, label updates and data packets are implemented in the adapter. show_note drawing, arbitrary route geometry, movement actions and a generalized UML editor remain out of scope. Actual MP4 review and phone-size legibility are still required.
