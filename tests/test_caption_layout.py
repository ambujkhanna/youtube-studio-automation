import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pipeline"))
from caption_layout import caption_chunks, caption_lines, caption_font_size


class CaptionLayoutTests(unittest.TestCase):
    def test_long_phrase_wraps_inside_two_lines(self):
        words = ["THE", "APPLICATION", "CAN"]
        rows = caption_lines(words, max_chars=18)
        self.assertLessEqual(len(rows), 2)
        self.assertEqual([w for row in rows for w in row], words)
        self.assertTrue(all(len(" ".join(row)) <= 18 for row in rows))

    def test_chunks_preserve_word_order_and_limit_width(self):
        timed = [
            ("THE", 0.0, 0.2), ("APPLICATION", 0.2, 0.6),
            ("CAN", 0.6, 0.8), ("ASSEMBLE", 0.8, 1.1),
            ("CONTEXT", 1.1, 1.4), ("SAFELY", 1.4, 1.7),
        ]
        chunks = caption_chunks(timed, max_words=3, max_chars=18, max_lines=2)
        self.assertEqual([w[0] for chunk in chunks for w in chunk],
                         [w[0] for w in timed])
        self.assertTrue(all(len(chunk) <= 3 for chunk in chunks))
        self.assertTrue(all(len(caption_lines([w[0] for w in chunk], 18)) <= 2
                            for chunk in chunks))


    def test_default_groups_allow_four_words_and_two_readable_lines(self):
        timed = [
            ("RETRIEVAL", 0.0, 0.3), ("AUGMENTED", 0.3, 0.6),
            ("GENERATION", 0.6, 0.9), ("EXPLAINED", 0.9, 1.2),
        ]
        chunks = caption_chunks(timed)
        self.assertEqual(len(chunks), 1)
        self.assertLessEqual(len(caption_lines([w[0] for w in chunks[0]])), 2)
        self.assertGreaterEqual(caption_font_size([w[0] for w in chunks[0]]), 60)

    def test_long_tokens_reduce_font_size(self):
        self.assertGreater(caption_font_size(["RAG", "WORKS"]),
                           caption_font_size(["ARCHITECTURE", "CONFIGURATION"]))


if __name__ == "__main__":
    unittest.main()
