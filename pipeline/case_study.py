"""Pure helpers for the AInation case-study renderer."""

# Minimums are enforced so the question and evidence remain readable on a phone.
CONTEXT_FONT_SIZES = {
    "question_label": (24, 22),
    "question": (26, 23),
    "passage_label": (24, 22),
    "passage": (25, 22),
}

# The context illustration is scaled around its centre. Keep both packet arrows
# in the narrow channel between the left text cards and the LLM card; starting
# at -68 made the scaled arrows cross the final words in the passage card.
CONTEXT_ILLUSTRATION_SCALE = 1.28
CONTEXT_TEXT_RIGHT_EDGE = -200 + 115 * CONTEXT_ILLUSTRATION_SCALE
CONTEXT_LLM_LEFT_EDGE = 20 * CONTEXT_ILLUSTRATION_SCALE
CONTEXT_ARROW_START_X = -36
CONTEXT_ARROW_END_X = 8


def context_parts(text):
    """Split the authored RAG context into its question and retrieved passage."""
    value = str(text or "")
    q_prefix = "QUESTION: "
    separator = " / PASSAGE: "
    if not value.startswith(q_prefix) or separator not in value:
        return value, ""
    question, passage = value[len(q_prefix):].split(separator, 1)
    return question.strip(), passage.strip()


def case_study_footer(stage, text):
    """Return supporting footer copy without repeating content already laid out in a visual stage."""
    if stage == "context":
        return ""
    return str(text or "")
