import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pipeline"))
from case_study import context_parts, case_study_footer, CONTEXT_FONT_SIZES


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

    def test_other_stages_keep_their_supporting_footer(self):
        self.assertEqual(case_study_footer("search", "Expense claim deadline"), "Expense claim deadline")
        self.assertEqual(case_study_footer("answer", None), "")


if __name__ == "__main__":
    unittest.main()
