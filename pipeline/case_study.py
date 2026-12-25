"""Pure helpers for the AInation case-study renderer."""

# Minimums are enforced so the question and evidence remain readable on a phone.
CONTEXT_FONT_SIZES = {
    "question_label": (24, 22),
    "question": (26, 23),
    "passage_label": (24, 22),
    "passage": (25, 22),
}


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
