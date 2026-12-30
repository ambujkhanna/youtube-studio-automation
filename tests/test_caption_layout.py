import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pipeline"))
from caption_layout import ass_safe_word, caption_chunks, text_units


class CaptionLayoutTests(unittest.TestCase):
    def test_long_hyphenated_technical_term_wraps_at_semantic_boundaries(self):
        rendered = ass_safe_word("SOURCE-TO-INTERMEDIATE-REPRESENTATION")
        self.assertIn(r"\N", rendered)
        self.assertEqual("".join(rendered.split(r"\N")), "SOURCE-TO-INTERMEDIATE-REPRESENTATION")
        self.assertTrue(all(text_units(row) <= 13.5 for row in rendered.split(r"\N")))

    def test_long_unhyphenated_identifier_is_bounded(self):
        rendered = ass_safe_word("EXPERIMENTALPROGRAMMINGLANGUAGE")
        self.assertIn(r"\N", rendered)
        self.assertTrue(all(text_units(row) <= 13.5 for row in rendered.split(r"\N")))

    def test_caption_groups_respect_word_and_width_limits(self):
        words = [[w, 0.0, 0.2] for w in ["RATTLE", "PROVES", "CODE", "SOURCE-TO-INTERMEDIATE-REPRESENTATION", "STAYS", "TRUSTED"]]
        groups = caption_chunks(words, max_words=3, max_units=18.0)
        self.assertTrue(all(len(group) <= 3 for group in groups))
        self.assertEqual([w[0] for group in groups for w in group], [w[0] for w in words])
        self.assertTrue(all(sum(min(text_units(w[0]), 18.0) for w in group) + max(0, len(group)-1)*0.65 <= 19.3 for group in groups))


if __name__ == "__main__":
    unittest.main()
