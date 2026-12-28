import ast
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



class SceneLayoutRegressionTests(unittest.TestCase):
    @staticmethod
    def _function(source, name):
        tree = ast.parse(source)
        return next(
            node for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name == name
        )

    def test_four_node_flow_labels_fit_inside_their_slots(self):
        source = (ROOT / "pipeline" / "scenes.py").read_text(encoding="utf-8")
        helper = self._function(source, "flow_label_max_width")
        namespace = {}
        module = ast.Module(body=[helper], type_ignores=[])
        exec(compile(module, "pipeline/scenes.py", "exec"), namespace)
        board_width = 780.0
        node_spacing = board_width * 0.62 / 3
        label_width = namespace["flow_label_max_width"](board_width, node_spacing)
        self.assertLessEqual(label_width + 24, node_spacing)
        self.assertLess(label_width, board_width * 0.28)

    def test_flow_renderer_uses_gap_constrained_label_width(self):
        source = (ROOT / "pipeline" / "scenes.py").read_text(encoding="utf-8")
        flow = self._function(source, "build_flow")
        names = {node.id for node in ast.walk(flow) if isinstance(node, ast.Name)}
        self.assertIn("flow_label_max_width", names)
        self.assertIn("label_width", names)
        calls = [
            node for node in ast.walk(flow)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "big_text"
        ]
        self.assertTrue(any(
            any(isinstance(arg, ast.Name) and arg.id == "label_width" for arg in call.args)
            for call in calls
        ))

    def test_rattle_proof_stage_does_not_duplicate_the_shared_title(self):
        source = (ROOT / "pipeline" / "rattle_scene.py").read_text(encoding="utf-8")
        proof = self._function(source, "_stage_proof")
        duplicate_titles = [
            node for node in ast.walk(proof)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "pill"
            and any(
                isinstance(value, ast.Constant) and value.value == "ARRAY BOUNDS PROOF"
                for value in ast.walk(node)
            )
        ]
        self.assertEqual(duplicate_titles, [])
        build = self._function(source, "build")
        self.assertTrue(any(
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "pill"
            for node in ast.walk(build)
        ))

    def test_baseline_dad_voice_speed_is_increased_consistently(self):
        for episode_path in (
            "episodes/ep004-how-chatgpt-works/episode.json",
            "episodes/ep035-how-self-driving-cars-see/episode.json",
            "episodes/ep049-mcp-host-client-server/episode.json",
            "episodes/ep069-rag-ingestion-indexing-pipeline/episode.json",
            "episodes/ep089-anthropic-rattle-verified-programming-language/episode.json",
        ):
            episode = load_episode(episode_path)
            self.assertGreaterEqual(episode["voices"]["DAD"][1], 1.05)

    def test_opening_hook_has_editorial_tag_and_depth_treatment(self):
        source = (ROOT / "pipeline" / "finish.py").read_text(encoding="utf-8")
        self.assertIn("TODAY'S QUESTION", source)
        self.assertIn(r"\\bord6\\shad6", source)
        self.assertIn("Hook", source)

    def test_room_props_receive_soft_contact_shadows(self):
        source = (ROOT / "pipeline" / "bg_line.py").read_text(encoding="utf-8")
        self.assertIn("def soft_shadow", source)
        self.assertIn("plant pot shadow", source)
        self.assertIn("book spines read as softly lit objects", source)

    def test_all_baseline_board_item_cues_follow_spoken_order(self):
        episode_paths = (
            "episodes/ep004-how-chatgpt-works/episode.json",
            "episodes/ep035-how-self-driving-cars-see/episode.json",
            "episodes/ep049-mcp-host-client-server/episode.json",
            "episodes/ep069-rag-ingestion-indexing-pipeline/episode.json",
            "episodes/ep089-anthropic-rattle-verified-programming-language/episode.json",
        )
        for episode_path in episode_paths:
            episode = load_episode(episode_path)
            for line_number, line in enumerate(episode["lines"], start=1):
                board = line.get("board", {})
                items = board.get("items", board.get("rows", []))
                cues = [str(item["cue"]).casefold() for item in items if item.get("cue")]
                if len(cues) < 2:
                    continue
                positions = [line["text"].casefold().find(cue) for cue in cues]
                with self.subTest(episode=episode_path, line=line_number):
                    self.assertTrue(all(position >= 0 for position in positions))
                    self.assertEqual(positions, sorted(positions))

    def test_road_scene_actor_slots_do_not_overlap(self):
        source = (ROOT / "pipeline" / "scenes.py").read_text(encoding="utf-8")
        helper = self._function(source, "road_scene_actor_slots")
        namespace = {}
        module = ast.Module(body=[helper], type_ignores=[])
        exec(compile(module, "pipeline/scenes.py", "exec"), namespace)
        slots = namespace["road_scene_actor_slots"](0.0, 800.0, 3)
        self.assertEqual(len(slots), 3)
        self.assertTrue(all((b - a) >= 116 for a, b in zip(slots, slots[1:])))

    def test_road_scene_keeps_car_and_actor_detection_in_separate_zones(self):
        source = (ROOT / "pipeline" / "scenes.py").read_text(encoding="utf-8")
        road = self._function(source, "build_road_scene")
        names = {node.id for node in ast.walk(road) if isinstance(node, ast.Name)}
        self.assertIn("road_scene_actor_slots", names)
        self.assertIn("car_y", names)
        self.assertIn("actor_y", names)


if __name__ == "__main__":
    unittest.main()
