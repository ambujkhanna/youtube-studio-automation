import unittest

from scenes import _case_study_context_parts


class CaseStudyContextPartsTests(unittest.TestCase):
    def test_splits_real_question_and_retrieved_passage(self):
        question, passage = _case_study_context_parts(
            "QUESTION: How many days to file? / PASSAGE: Submit expense claims within 30 days after the trip."
        )
        self.assertEqual(question, "How many days to file?")
        self.assertEqual(passage, "Submit expense claims within 30 days after the trip.")

    def test_missing_or_unstructured_context_is_safe(self):
        self.assertEqual(_case_study_context_parts(""), ("", ""))
        self.assertEqual(_case_study_context_parts("Context unavailable"), ("Context unavailable", ""))


if __name__ == "__main__":
    unittest.main()
