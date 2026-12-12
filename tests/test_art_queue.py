import json
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
import art_queue


class CustomScriptArtDiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "scripts").mkdir()
        for name in ("ready.txt", "uploaded.txt", "invalid.txt"):
            (self.root / "scripts" / name).write_text("placeholder", encoding="utf-8")
        self.root_patch = patch.object(art_queue, "ROOT", str(self.root))
        self.root_patch.start()

        def build(path):
            name = Path(path).name
            if name == "invalid.txt":
                return None, None, ["invalid script"]
            episode_id = name.replace(".txt", "")
            return {"id": episode_id, "title": episode_id, "lines": []}, None, []

        self.module_patch = patch.dict(sys.modules, {
            "script2episode": types.SimpleNamespace(build=build),
            "validate_episode": types.SimpleNamespace(check=lambda path: []),
        })
        self.module_patch.start()

    def tearDown(self):
        self.module_patch.stop()
        self.root_patch.stop()
        self.temp.cleanup()

    def test_custom_scripts_include_pending_and_skip_uploaded_and_invalid(self):
        diagnostics = {}
        episodes = art_queue._custom_script_episodes(
            {"uploaded": {"status": "uploaded"}}, diagnostics
        )
        self.assertEqual([episode["id"] for episode in episodes], ["ready"])
        self.assertEqual(diagnostics["custom_scripts"], {
            "discovered": 3, "eligible": 1, "invalid": 1, "already_done": 1
        })
        self.assertEqual(Path(episodes[0]["_file"]).name, "ready.txt")

    def test_checked_in_custom_scripts_pass_discovery_and_validation(self):
        repo_root = Path(__file__).resolve().parents[1]
        fake_script2episode = sys.modules.pop("script2episode")
        fake_validator = sys.modules.pop("validate_episode")
        try:
            with patch.object(art_queue, "ROOT", str(repo_root)):
                diagnostics = {}
                episodes = art_queue._custom_script_episodes(art_queue._state("custom"), diagnostics)
        finally:
            sys.modules["script2episode"] = fake_script2episode
            sys.modules["validate_episode"] = fake_validator
        self.assertGreater(diagnostics["custom_scripts"]["discovered"], 0)
        self.assertGreater(diagnostics["custom_scripts"]["eligible"], 0)
        self.assertTrue(all(episode.get("lines") for episode in episodes))

    def test_upcoming_includes_custom_scripts_and_reports_queue_counts(self):
        with patch.object(art_queue, "KIDS", False), \
             patch.object(art_queue, "_eps", return_value=[]), \
             patch.object(art_queue, "_state", side_effect=lambda folder: (
                 {"uploaded": {"status": "uploaded"}} if folder == "custom" else {}
             )):
            diagnostics = {}
            episodes = art_queue.upcoming(7, diagnostics)
        self.assertEqual([episode["id"] for episode in episodes], ["ready"])
        self.assertEqual(diagnostics["custom_scripts"]["selected"], 1)
        self.assertEqual(diagnostics["episodes_selected"], 1)
        self.assertEqual(diagnostics["trend_shorts"]["historical_records"], 0)


if __name__ == "__main__":
    unittest.main()
