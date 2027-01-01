import json
import os
import tempfile
import unittest

from validate_episode import check


class TechnicalArchitectureValidationTests(unittest.TestCase):
    def _episode(self, items):
        return {
            "id": "architecture-test",
            "title": "Architecture validation test",
            "description": "Test episode",
            "hashtags": ["#AI"],
            "cast": ["DAD", "TEEN"],
            "lines": [
                {"who": "DAD", "text": "How does the system work?", "board": {
                    "type": "architecture", "title": "SYSTEM FLOW", "items": items}},
                {"who": "TEEN", "text": "The system processes data."},
                {"who": "DAD", "text": "What happens after that?"},
                {"who": "TEEN", "text": "The next service receives the result."},
                {"who": "DAD", "text": "How does it continue?"},
                {"who": "TEEN", "text": "It passes the information downstream."},
                {"who": "DAD", "text": "And what is the final step?"},
                {"who": "TEEN", "text": "The output is returned to the caller."},
                {"who": "DAD", "text": "Subscribe to the channel!"}
            ]
        }

    def _check(self, episode):
        with tempfile.NamedTemporaryFile("w", suffix=".json", encoding="utf-8", delete=False) as f:
            json.dump(episode, f, ensure_ascii=False)
            path = f.name
        try:
            return check(path)
        finally:
            os.unlink(path)

    def test_valid_architecture_with_four_nodes(self):
        nodes = [
            {"label": "Documents", "icon": "📄"},
            {"label": "Chunking", "icon": "🧩"},
            {"label": "Embeddings", "icon": "🧠"},
            {"label": "Vector store", "icon": "🗄️"}
        ]
        self.assertEqual(self._check(self._episode(nodes)), [])

    def test_architecture_requires_two_to_five_nodes(self):
        self.assertTrue(any("architecture needs 2-5 nodes" in e
                            for e in self._check(self._episode([{"label": "Only one"}]))))

    def test_architecture_nodes_require_labels(self):
        nodes = [{"label": "Input"}, {"icon": "⚙️"}]
        self.assertTrue(any("architecture node is missing label" in e
                            for e in self._check(self._episode(nodes))))


if __name__ == "__main__":
    unittest.main()
