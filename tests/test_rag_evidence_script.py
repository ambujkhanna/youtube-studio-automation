"""Regression coverage for the evidence-led AInation RAG case-study script."""
import os
import unittest

import script2episode
import scenes


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class RagEvidenceScriptTests(unittest.TestCase):
    def test_evidence_script_converts_to_all_seven_cued_case_study_screens(self):
        path = os.path.join(ROOT, "scripts", "what-is-rag-evidence.txt")
        episode, _, problems = script2episode.build(path)

        self.assertEqual(problems, [])
        self.assertIsNotNone(episode)
        self.assertTrue(callable(scenes.BUILDERS.get("case_study")))
        lines = episode["lines"]
        stages = [
            line.get("board", {}).get("stage")
            for line in lines
            if line.get("board", {}).get("type") == "case_study"
        ]
        self.assertEqual(
            stages,
            ["document", "question", "search", "evidence", "context", "answer", "caveat"],
        )
        for line in lines:
            board = line.get("board", {})
            if board.get("type") != "case_study":
                continue
            self.assertTrue(board.get("cue"))
            self.assertIn(board["cue"].casefold(), line["text"].casefold())
            self.assertTrue(board.get("text"))


if __name__ == "__main__":
    unittest.main()
