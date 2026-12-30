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
            ["Model proposes", "Host checks", "Client sends", "Server validates"],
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
        self.assertIn("Cool window bounce and warm lamp bounce", source)
        self.assertIn("Plant leaves have a light-facing edge", source)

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

    def test_road_scene_layout_separates_actor_labels_from_car_tracking_box(self):
        source = (ROOT / "pipeline" / "scenes.py").read_text(encoding="utf-8")
        helpers = [
            self._function(source, "road_scene_actor_slots"),
            self._function(source, "road_scene_layout"),
        ]
        namespace = {}
        module = ast.Module(body=helpers, type_ignores=[])
        exec(compile(module, "pipeline/scenes.py", "exec"), namespace)
        layout = namespace["road_scene_layout"](42.0, 758.0, 450.0, 673.0, 3, "traffic", 400.0)
        actor_label_bottom = layout["actor_y"] + 90
        car_tracking_top = layout["car_y"] - 95
        self.assertGreaterEqual(car_tracking_top - actor_label_bottom, 40)

    def test_roadworks_obstacle_lane_is_clear_of_car_tracking_box(self):
        source = (ROOT / "pipeline" / "scenes.py").read_text(encoding="utf-8")
        helpers = [
            self._function(source, "road_scene_actor_slots"),
            self._function(source, "road_scene_layout"),
        ]
        namespace = {}
        module = ast.Module(body=helpers, type_ignores=[])
        exec(compile(module, "pipeline/scenes.py", "exec"), namespace)
        layout = namespace["road_scene_layout"](42.0, 758.0, 450.0, 673.0, 3, "hazards", 400.0)
        car_tracking_right = layout["car_track_right"] + 118
        obstacle_left = min(layout["cone_xs"]) - 32
        self.assertGreaterEqual(obstacle_left - car_tracking_right, 80)

    def test_road_scene_renderer_uses_the_checked_layout(self):
        source = (ROOT / "pipeline" / "scenes.py").read_text(encoding="utf-8")
        road = self._function(source, "build_road_scene")
        names = {node.id for node in ast.walk(road) if isinstance(node, ast.Name)}
        self.assertIn("road_scene_layout", names)
        self.assertIn("layout", names)
        self.assertIn("car_y", names)

    def test_room_props_use_gradients_highlights_and_contact_shadows(self):
        source = (ROOT / "pipeline" / "bg_line.py").read_text(encoding="utf-8")
        props = self._function(source, "_props")
        names = {node.id for node in ast.walk(props) if isinstance(node, ast.Name)}
        attrs = {node.attr for node in ast.walk(props) if isinstance(node, ast.Attribute)}
        self.assertIn("soft_shadow", names)
        self.assertIn("_shade", names)
        self.assertIn("setShader", attrs)
        self.assertIn("drawLine", attrs)



    def test_mcp_call_flow_shows_model_proposal_before_host_gate(self):
        episode = load_episode("episodes/ep049-mcp-host-client-server/episode.json")
        items = episode["lines"][7]["board"]["items"]
        self.assertEqual(
            [(item["label"], item["cue"]) for item in items],
            [
                ("Model proposes", "model"),
                ("Host checks", "host"),
                ("Client sends", "client"),
                ("Server validates", "server"),
            ],
        )

    def test_self_driving_car_thumbnail_headline_is_clear(self):
        episode = load_episode("episodes/ep035-how-self-driving-cars-see/episode.json")
        self.assertEqual(episode["cover_text"], "SENSE THEN DECIDE")


    def test_rattle_backend_proof_pill_has_room_for_label(self):
        source = (ROOT / "pipeline" / "rattle_scene.py").read_text(encoding="utf-8")
        stage = self._function(source, "_stage_compiler")
        widths = []
        for node in ast.walk(stage):
            if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute):
                continue
            if node.func.attr != "pill" or len(node.args) < 7:
                continue
            label = node.args[3]
            width = node.args[-1]
            if isinstance(label, ast.Constant) and label.value == "BACKEND PROOF":
                if isinstance(width, ast.Constant):
                    widths.append(width.value)
        self.assertTrue(widths)
        self.assertGreaterEqual(widths[0], 260)


    def test_rattle_proof_status_pill_is_lifted_clear_of_monitor_edge(self):
        source = (ROOT / "pipeline" / "rattle_scene.py").read_text(encoding="utf-8")
        stage = self._function(source, "_stage_proof")
        ys = []
        for node in ast.walk(stage):
            if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute):
                continue
            if node.func.attr != "pill" or len(node.args) < 4:
                continue
            label = node.args[3]
            if isinstance(label, ast.Constant) and label.value == "AnTT CHECKS THE PROOF":
                ys.append(node.args[2])
        self.assertTrue(ys)
        y = ys[0]
        self.assertIsInstance(y, ast.BinOp)
        self.assertIsInstance(y.left, ast.Name)
        self.assertEqual(y.left.id, "cy")
        self.assertIsInstance(y.right, ast.Constant)
        self.assertEqual(y.right.value, 190)


    def test_dad_voice_speed_is_noticeably_brisker(self):
        source = (ROOT / "pipeline" / "tts.py").read_text(encoding="utf-8")
        module = ast.parse(source)
        assignment = next(
            node for node in module.body
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "VOICES" for target in node.targets)
        )
        voices = {
            key.value: value
            for key, value in zip(assignment.value.keys, assignment.value.values)
            if isinstance(key, ast.Constant)
        }
        dad_speed = voices["DAD"].elts[1]
        self.assertIsInstance(dad_speed, ast.Constant)
        self.assertGreaterEqual(dad_speed.value, 1.12)


    def test_episode_voice_override_cannot_undo_dad_speed_floor(self):
        source = (ROOT / "pipeline" / "voice_config.py").read_text(encoding="utf-8")
        helper = self._function(source, "apply_dad_speed_floor")
        namespace = {}
        module = ast.Module(body=[helper], type_ignores=[])
        exec(compile(module, "pipeline/voice_config.py", "exec"), namespace)
        apply_floor = namespace["apply_dad_speed_floor"]
        episode_voices = {"DAD": ("am_michael", 1.06), "TEEN": ("af_heart", 1.05)}
        self.assertEqual(apply_floor(episode_voices, "full")["DAD"][1], 1.12)
        self.assertEqual(apply_floor(episode_voices, "short")["DAD"][1], 1.14)
        faster_override = {"DAD": ("am_michael", 1.2)}
        self.assertEqual(apply_floor(faster_override, "full")["DAD"][1], 1.2)


    def test_mcp_host_orchestration_uses_application_visual_not_compass(self):
        episode = load_episode("episodes/ep049-mcp-host-client-server/episode.json")
        board = episode["lines"][1]["board"]
        self.assertEqual(board["icon"], "🖥️")
        self.assertIn("Host owns orchestration", board["text"])

    def test_rag_ocr_and_chunk_stages_use_topic_relevant_icons(self):
        episode = load_episode("episodes/ep069-rag-ingestion-indexing-pipeline/episode.json")
        extract_items = episode["lines"][1]["board"]["items"]
        ocr = next(item for item in extract_items if item["label"] == "OCR scans")
        self.assertEqual(ocr["icon"], "🧾")
        chunk_items = episode["lines"][3]["board"]["items"]
        chunk = next(item for item in chunk_items if item["label"] == "Chunk")
        self.assertEqual(chunk["icon"], "🧱")

    def test_chunking_episode_title_uses_chunk_blocks_not_scissors(self):
        episode = load_episode("episodes/ep076-rag-chunking-strategies/episode.json")
        self.assertEqual(episode["lines"][0]["board"]["right"]["icon"], "🧱")

    def test_road_scene_has_shaded_asphalt_and_subtle_car_reflection(self):
        source = (ROOT / "pipeline" / "scenes.py").read_text(encoding="utf-8")
        road = self._function(source, "build_road_scene")
        literals = {node.value for node in ast.walk(road) if isinstance(node, ast.Constant) and isinstance(node.value, str)}
        self.assertIn("#303B4A", literals)
        self.assertIn("#A9C9E8", literals)
        self.assertIn("#DCEBFA", literals)
        self.assertIn("clipRect", {node.attr for node in ast.walk(road) if isinstance(node, ast.Attribute)})
        self.assertIn("blur", {node.arg for node in ast.walk(road) if isinstance(node, ast.keyword)})

if __name__ == "__main__":
    unittest.main()
