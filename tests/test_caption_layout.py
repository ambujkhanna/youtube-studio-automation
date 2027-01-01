
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pipeline"))

from caption_layout import (
    ass_safe_word,
    caption_chunks,
    caption_lines,
    caption_font_size,
    long_form_ass_styles,
    short_form_ass_style,
    text_units,
)


class CaptionLayoutTests(unittest.TestCase):

    def test_long_phrase_wraps_inside_two_lines(self):
        words = ["THE", "APPLICATION", "CAN"]
        rows = caption_lines(words, max_chars=18)

        self.assertLessEqual(len(rows), 2)
        self.assertEqual(
            [word for row in rows for word in row],
            words,
        )
        self.assertTrue(
            all(len(" ".join(row)) <= 18 for row in rows)
        )

    def test_chunks_preserve_word_order_and_fit_safe_width(self):
        timed = [
            ("THE", 0.0, 0.2),
            ("APPLICATION", 0.2, 0.6),
            ("CAN", 0.6, 0.8),
            ("ASSEMBLE", 0.8, 1.1),
            ("CONTEXT", 1.1, 1.4),
            ("SAFELY", 1.4, 1.7),
        ]

        chunks = caption_chunks(
            timed,
            max_words=3,
            max_chars=18,
            max_lines=2,
        )

        self.assertEqual(
            [word[0] for chunk in chunks for word in chunk],
            [word[0] for word in timed],
        )
        self.assertTrue(all(len(chunk) <= 3 for chunk in chunks))
        self.assertTrue(
            all(
                len(caption_lines([word[0] for word in chunk], 18)) <= 2
                for chunk in chunks
            )
        )

    def test_short_captions_are_large_and_long_tokens_shrink(self):
        self.assertGreaterEqual(
            caption_font_size(["RAG", "WORKS"]),
            104,
        )
        self.assertEqual(
            caption_font_size(["RAG", "WORKS"]),
            108,
        )
        self.assertGreater(
            caption_font_size(["RAG", "WORKS"]),
            caption_font_size(["ARCHITECTURE", "CONFIGURATION"]),
        )

    def test_long_form_ass_style_uses_widescreen_font_and_safe_margins(self):
        shorts = (
            "Style: Cap,Poppins,96,&H00FFFFFF,&H00FFFFFF,"
            "&H00000000,&H64000000,1,0,0,0,100,100,0,0,"
            "1,7,3,2,64,64,300,1"
        )

        result = long_form_ass_styles([
            shorts,
            "Style: Who,M PLUS U SemiBold,40",
        ])

        fields = result[0].split(",")

        self.assertEqual(fields[2], "58")
        self.assertEqual(fields[16:18], ["3", "2"])
        self.assertEqual(fields[19:22], ["40", "800", "24"])
        self.assertIn("Poppins", fields[1])
        self.assertEqual(
            result[1],
            "Style: Who,M PLUS U SemiBold,40",
        )

    def test_default_caption_groups_are_three_words_max(self):
        timed = [
            ("THE", 0, 0.2),
            ("MODEL", 0.2, 0.4),
            ("USES", 0.4, 0.6),
            ("CONTEXT", 0.6, 0.9),
        ]

        chunks = caption_chunks(timed)

        self.assertEqual(
            [len(chunk) for chunk in chunks],
            [3, 1],
        )

    def test_long_hyphenated_technical_term_wraps_at_semantic_boundaries(self):
        original = "SOURCE-TO-INTERMEDIATE-REPRESENTATION"
        rendered = ass_safe_word(original)

        self.assertIn(r"\N", rendered)
        self.assertEqual(
            "".join(rendered.split(r"\N")),
            original,
        )
        self.assertTrue(
            all(
                text_units(row) <= 13.5
                for row in rendered.split(r"\N")
            )
        )

    def test_long_unhyphenated_identifier_is_bounded(self):
        rendered = ass_safe_word(
            "EXPERIMENTALPROGRAMMINGLANGUAGE"
        )

        self.assertIn(r"\N", rendered)
        self.assertTrue(
            all(
                text_units(row) <= 13.5
                for row in rendered.split(r"\N")
            )
        )

    def test_caption_groups_respect_word_and_width_limits(self):
        words = [
            [word, 0.0, 0.2]
            for word in [
                "RATTLE",
                "PROVES",
                "CODE",
                "SOURCE-TO-INTERMEDIATE-REPRESENTATION",
                "STAYS",
                "TRUSTED",
            ]
        ]

        groups = caption_chunks(
            words,
            max_words=3,
            max_units=18.0,
        )

        self.assertTrue(
            all(len(group) <= 3 for group in groups)
        )

        self.assertEqual(
            [word[0] for group in groups for word in group],
            [word[0] for word in words],
        )

        self.assertTrue(
            all(
                sum(
                    min(text_units(word[0]), 18.0)
                    for word in group
                )
                + max(0, len(group) - 1) * 0.65
                <= 19.3
                for group in groups
            )
        )



    def test_portrait_caption_style_uses_lower_safe_band(self):
        fields = short_form_ass_style().split(",")
        self.assertEqual(fields[21], "220")
        self.assertEqual(fields[19:21], ["64", "64"])

    def test_widescreen_caption_anchor_sits_below_the_board(self):
        from caption_layout import long_form_caption_position

        self.assertEqual(
            long_form_caption_position(1920, 1080),
            r"{\an2\pos(540,1030)}",
        )

    def test_hook_kicker_is_hidden_in_widescreen_longform(self):
        from caption_layout import hook_kicker_enabled

        self.assertFalse(hook_kicker_enabled(True))
        self.assertTrue(hook_kicker_enabled(False))

    def test_finish_imports_caption_helpers_as_executable_code(self):
        import ast
        finish_path = os.path.join(os.path.dirname(__file__), "..", "pipeline", "finish.py")
        with open(finish_path, encoding="utf-8") as source_file:
            tree = ast.parse(source_file.read(), filename=finish_path)
        imported = {
            alias.name
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom) and node.module == "caption_layout"
            for alias in node.names
        }
        self.assertIn("ass_safe_word", imported)
        self.assertIn("caption_chunks", imported)
        self.assertIn("short_form_ass_style", imported)


if __name__ == "__main__":
    unittest.main()
