"""Regression tests for dialogue-paced topic boards in custom scripts."""
import os
import tempfile
import unittest

import script2episode


class ScriptEpisodeVisualTests(unittest.TestCase):
    def test_rag_script_gets_offline_and_online_architecture_boards(self):
        source = """TITLE: What Is RAG? How AI Uses Your Data
---
DAD: What is RAG, and how does it help an AI answer with your own data?
TEEN: RAG retrieves relevant external knowledge for a language model.
DAD: Where does the data start?
TEEN: The ingestion pipeline loads documents and splits them into chunks.
DAD: How does it make those chunks searchable?
TEEN: An embedding model creates vectors that are indexed in a vector database.
DAD: What happens when a user asks a question?
TEEN: The query becomes a vector and similarity search retrieves relevant chunks.
DAD: Who generates the final answer?
TEEN: The language model uses retrieved context to generate an answer.
DAD: Subscribe to AI Nation Studio!
"""
        with tempfile.NamedTemporaryFile("w", suffix=".txt", encoding="utf-8", delete=False) as handle:
            handle.write(source)
            path = handle.name
        try:
            episode, _, problems = script2episode.build(path)
        finally:
            os.unlink(path)
        self.assertEqual(problems, [])
        boards = [line.get("board", {}) for line in episode["lines"]]
        architecture = [b for b in boards if b.get("type") == "architecture"]
        self.assertGreaterEqual(len(architecture), 2)
        self.assertIn("OFFLINE INDEXING", [b.get("caption") for b in architecture])
        self.assertIn("ONLINE RETRIEVAL", [b.get("caption") for b in architecture])

    def test_tokenization_script_gets_staged_word_split_ids_and_sequence_boards(self):
        source = """TITLE: How AI Turns a Word Into Tokens
---
DAD: Does an AI model always process a whole word as one piece?
TEEN: No. A tokenizer can split text into smaller pieces called tokens.
DAD: Can you show me a simple example?
TEEN: The word "playing" can be split into "play" and "ing".
DAD: So the model receives those two pieces?
TEEN: Yes. Each token is represented by a numerical ID that the model processes.
DAD: Are those IDs the same for every tokenizer?
TEEN: No. The IDs depend on the tokenizer vocabulary and are not universal.
DAD: And the model reads them as a sequence?
TEEN: Exactly. The order of the token sequence matters.
TEEN: Subscribe to AI Nation Studio, and share this with a friend!
"""
        with tempfile.NamedTemporaryFile("w", suffix=".txt", encoding="utf-8", delete=False) as handle:
            handle.write(source)
            path = handle.name
        try:
            episode, _, problems = script2episode.build(path)
        finally:
            os.unlink(path)

        self.assertEqual(problems, [])
        boards = [line.get("board", {}) for line in episode["lines"]]
        token_boards = [board for board in boards if board.get("type") == "tokens"]
        self.assertTrue(any(board.get("mode") == "split" for board in token_boards))
        self.assertTrue(any(board.get("mode") == "ids" for board in token_boards))
        self.assertTrue(any(board.get("mode") == "sequence" for board in token_boards))

if __name__ == "__main__":
    unittest.main()
