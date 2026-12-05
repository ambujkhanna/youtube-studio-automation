"""Regression tests for dialogue-paced topic boards in custom scripts."""
import os
import tempfile
import unittest

import script2episode


class ScriptEpisodeVisualTests(unittest.TestCase):
    def test_tokenization_script_gets_a_fresh_board_for_each_dialogue_line(self):
        source = """TITLE: How Does AI Turn Text Into Tokens?
---
DAD: How does AI turn these words into tokens?
TEEN: AI breaks text into smaller pieces called tokens.
DAD: Is each token always a whole word?
TEEN: Not always. Some short words stay whole.
DAD: What happens to a longer word?
TEEN: It can split into smaller pieces that the model can process.
DAD: Why does AI need these pieces?
TEEN: Tokens help the model work with text in a consistent way.
DAD: So tokens are like building blocks for language?
TEEN: The model uses them to predict what comes next.
DAD: That makes more sense now!
"""
        with tempfile.NamedTemporaryFile("w", suffix=".txt", encoding="utf-8", delete=False) as handle:
            handle.write(source)
            path = handle.name
        try:
            episode, _, problems = script2episode.build(path)
        finally:
            os.unlink(path)

        self.assertEqual(problems, [])
        dialogue = [line for line in episode["lines"] if line.get("who") in ("DAD", "TEEN")]
        self.assertGreaterEqual(len(dialogue), 10)
        self.assertTrue(all(line.get("board", {}).get("type") == "tokens" for line in dialogue))
        self.assertGreater(len({tuple(item["label"] for item in line["board"]["items"]) for line in dialogue}), 1)


if __name__ == "__main__":
    unittest.main()
