import ast
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pipeline"))
from case_study import (
    context_parts,
    case_study_footer,
    CONTEXT_FONT_SIZES,
    CONTEXT_ILLUSTRATION_SCALE,
    CONTEXT_TEXT_RIGHT_EDGE,
    CONTEXT_LLM_LEFT_EDGE,
    CONTEXT_ARROW_START_X,
    CONTEXT_ARROW_END_X,
)


class CaseStudyContextPartsTests(unittest.TestCase):
    def test_splits_real_question_and_retrieved_passage(self):
        question, passage = context_parts(
            "QUESTION: How many days to file? / PASSAGE: Submit expense claims within 30 days after the trip."
        )
        self.assertEqual(question, "How many days to file?")
        self.assertEqual(passage, "Submit expense claims within 30 days after the trip.")

    def test_missing_or_unstructured_context_is_safe(self):
        self.assertEqual(context_parts(""), ("", ""))
        self.assertEqual(context_parts("Context unavailable"), ("Context unavailable", ""))

    def test_context_stage_does_not_repeat_question_and_passage_in_footer(self):
        context = "QUESTION: How many days to file? / PASSAGE: Submit expense claims within 30 days after the trip."
        self.assertEqual(case_study_footer("context", context), "")

    def test_context_copy_has_phone_readable_minimum_sizes(self):
        for maximum, minimum in CONTEXT_FONT_SIZES.values():
            self.assertGreaterEqual(maximum, minimum)
            self.assertGreaterEqual(minimum, 22)

    def test_context_packet_arrows_clear_passage_text_and_llm_card(self):
        arrow_start = CONTEXT_ARROW_START_X * CONTEXT_ILLUSTRATION_SCALE
        arrow_end = CONTEXT_ARROW_END_X * CONTEXT_ILLUSTRATION_SCALE
        text_gap = arrow_start - CONTEXT_TEXT_RIGHT_EDGE
        model_gap = CONTEXT_LLM_LEFT_EDGE - arrow_end
        self.assertGreaterEqual(text_gap, 6)
        self.assertGreaterEqual(model_gap, 15)

    def test_renderer_uses_the_clearance_geometry_for_arrows_and_packets(self):
        scenes_path = os.path.join(os.path.dirname(__file__), "..", "pipeline", "scenes.py")
        with open(scenes_path, encoding="utf-8") as handle:
            source_text = handle.read()
        module = ast.parse(source_text)
        builder = next(
            node for node in module.body
            if isinstance(node, ast.FunctionDef) and node.name == "build_case_study"
        )
        source = ast.get_source_segment(source_text, builder)
        self.assertIn("cx+_CASE_STUDY_ARROW_START_X", source)
        self.assertIn("cx+_CASE_STUDY_ARROW_END_X", source)
        self.assertNotIn("cx-68", source)

    def test_other_stages_keep_their_supporting_footer(self):
        self.assertEqual(case_study_footer("search", "Expense claim deadline"), "Expense claim deadline")
        self.assertEqual(case_study_footer("answer", None), "")


if __name__ == "__main__":
    unittest.main()
