import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load_episode(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class BaselineVisualFixTests(unittest.TestCase):
    def assert_cue_driven_flow(self, episode_path, line_index, expected_labels):
        episode = load_episode(episode_path)
        line = episode["lines"][line_index]
        board = line.get("board", {})
        self.assertEqual(board.get("type"), "flow")
        items = board.get("items", [])
        self.assertEqual([item.get("label") for item in items], expected_labels)
        for item in items:
            cue = item.get("cue")
            self.assertTrue(cue, "every flow item needs a narration cue")
            self.assertIn(cue.casefold(), line["text"].casefold())

    def test_mcp_host_client_server_visual_is_cue_driven(self):
        self.assert_cue_driven_flow(
            "episodes/ep049-mcp-host-client-server/episode.json",
            7,
            ["Host checks", "Client sends", "Server validates"],
        )

    def test_rag_extraction_visual_is_cue_driven(self):
        self.assert_cue_driven_flow(
            "episodes/ep069-rag-ingestion-indexing-pipeline/episode.json",
            1,
            ["Read file", "Extract text", "OCR scans", "Parse tables"],
        )


if __name__ == "__main__":
    unittest.main()
