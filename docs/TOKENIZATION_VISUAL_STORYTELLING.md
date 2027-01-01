# Tokenization visual storytelling (AInation)

This prototype keeps the existing Dad–Teen cast, living-room scene and whiteboard. It improves only the explanation drawn on the board.

For the example word `playing`, the board now has three distinct visual beats:

1. **Split:** show the complete word, then reveal the two pieces `play` and `ing` as separate cards.
2. **Token IDs:** show one illustrative ID per piece. The asterisk and caption explicitly say these are illustrative IDs, not the actual IDs of a specific tokenizer.
3. **Sequence:** connect the pieces in order to show that the model receives a sequence.

The planner is deterministic and keyword-based. It does not run a real tokenizer and must not present the illustrative IDs as universal or factual IDs. A real tokenizer integration can be added later when the channel needs a specific model's exact tokenization.

Validation requires planner unit tests, script conversion checks, a render-only MP4 and visual review before merge. No publishing workflow is part of this change.
