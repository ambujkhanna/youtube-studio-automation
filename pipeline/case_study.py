"""Pure helpers for the AInation case-study renderer."""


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
