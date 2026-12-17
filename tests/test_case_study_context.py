import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pipeline"))
from case_study import context_parts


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


if __name__ == "__main__":
    unittest.main()
