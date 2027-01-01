"""Regression coverage for the evidence-led AInation RAG case-study script."""
import os
import unittest

import script2episode


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class RagEvidenceScriptTests(unittest.TestCase):
    def test_evidence_script_converts_to_all_seven_cued_case_study_screens(self):
        path = os.path.join(ROOT, "scripts", "what-is-rag-evidence.txt")
        episode, _, problems = script2episode.build(path)

        self.assertEqual(problems, [])
        self.assertIsNotNone(episode)
        lines = episode["lines"]
        spoken_words = sum(len(line["text"].split()) for line in lines)
        self.assertLessEqual(spoken_words, 230, "RAG long-form preview should stay within its planned narration budget")
        stages = [
            line.get("board", {}).get("stage")
            for line in lines
            if line.get("board", {}).get("type") == "case_study"
            and not line.get("board", {}).get("hold")
        ]
        self.assertEqual(
            stages,
            ["document", "question", "search", "evidence", "context", "answer", "caveat"],
        )
        for line in lines:
            board = line.get("board", {})
            self.assertIsNotNone(board, "case-study screen should remain visible on every dialogue line")
            if board.get("type") != "case_study":
                continue
            self.assertTrue(board.get("text"))
            if not board.get("hold"):
                self.assertTrue(board.get("cue"))
                self.assertIn(board["cue"].casefold(), line["text"].casefold())

    def test_last_case_study_screen_is_held_during_unannotated_follow_up_lines(self):
        path = os.path.join(ROOT, "scripts", "what-is-rag-evidence.txt")
        episode, _, problems = script2episode.build(path)

        self.assertEqual(problems, [])
        by_text = {line["text"]: line.get("board", {}) for line in episode["lines"]}
        follow_up = by_text["It needs the passage that actually answers me."]
        self.assertEqual(follow_up.get("type"), "case_study")
        self.assertEqual(follow_up.get("stage"), "search")
        self.assertTrue(follow_up.get("hold"))

        next_follow_up = by_text["What does the model receive?"]
        self.assertEqual(next_follow_up.get("stage"), "evidence")
        self.assertTrue(next_follow_up.get("hold"))

    def test_short_variant_keeps_seven_stages_within_short_duration_budget(self):
        path = os.path.join(ROOT, "scripts", "what-is-rag-evidence-short.txt")
        episode, _, problems = script2episode.build(path)

        self.assertEqual(problems, [])
        self.assertIsNotNone(episode)
        spoken_words = sum(len(line["text"].split()) for line in episode["lines"])
        self.assertLessEqual(spoken_words, 170)
        stages = [
            line.get("board", {}).get("stage")
            for line in episode["lines"]
            if line.get("board", {}).get("type") == "case_study"
            and not line.get("board", {}).get("hold")
        ]
        self.assertEqual(
            stages,
            ["document", "question", "search", "evidence", "context", "answer", "caveat"],
        )


if __name__ == "__main__":
    unittest.main()
