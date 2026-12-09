# Kinetic transcript styling — AInation Studio

Status: implementation planned; no renderer behaviour changed in this PR.

## Goal
Replace uniform, static dialogue text treatment with a more editorial, word-led treatment inspired by the supplied reference: strong typography, controlled font variation, and deliberate keyword emphasis. The treatment must improve comprehension without competing with the Dad–Teen conversation or the teaching board.

## Visual direction
- Keep the existing AInation studio palette and established Dad–Teen character design.
- Use one primary, highly legible sans-serif family; use a contrasting weight or restrained display face for emphasis rather than mixing decorative fonts.
- Emphasize one or two meaningful words per spoken line with a brand accent colour and/or a soft highlight capsule/underline.
- Reveal emphasis in sync with the existing word timings; avoid karaoke-style highlighting of every word.
- Keep dialogue text within phone-safe margins and away from faces, the board, and CTA/end-card areas.
- Use consistent speaker styling so Dad and Teen remain immediately distinguishable.

## Proposed episode data
Support optional line-level fields without changing existing scripts:
```json
{
  "text_style": "statement",
  "highlight": ["tokens", "building blocks"],
  "emphasis": "tokens"
}
```
The renderer must also support automatic keyword selection when these fields are absent. Explicit author hints take precedence. Unknown style names or unmatched keywords must fall back safely to the default style.

## Behaviour
1. Segment each dialogue line using the existing word timing data.
2. Select a small number of semantic keywords (explicit hints first; otherwise conservative topic-aware selection).
3. Render the line with readable phrase grouping and visual hierarchy.
4. Animate only the highlighted phrase/word at its spoken timestamp; keep the full sentence readable.
5. Respect existing scene/board timing and camera behaviour. This is an overlay enhancement, not a replacement for topic visuals.

## Accessibility and safety
- Maintain high text/background contrast and minimum phone-readable sizing.
- Never rely on colour alone: combine colour with weight, underline, or a subtle background shape.
- Avoid flashing, rapid word-by-word movement, and excessive all-caps.
- Clamp line length and wrap text; never crop dialogue or cover character faces.

## Acceptance criteria
- Existing episodes render unchanged when no styling metadata is present.
- AInation scripts can opt into style and keyword hints without breaking old script formats.
- Keyword emphasis follows actual word timings and does not drift between dialogue lines.
- At least three different dialogue layouts/styles are demonstrated, while retaining a consistent channel identity.
- Automated tests cover parsing, fallback, missing keywords, long phrases, and timestamp alignment.
- Review portrait MP4 frames at the opening, middle, and CTA before merging.

## Implementation boundary
Do not alter TTS, script dialogue, YouTube captions, publishing cadence, or upload behaviour. Keep this feature limited to the on-screen dialogue/text renderer.
