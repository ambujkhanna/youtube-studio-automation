import ast
import unittest
from pathlib import Path


ENGINE_PATH = Path(__file__).resolve().parents[1] / "pipeline" / "episode_engine.py"


class RattleSceneRegistrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = ENGINE_PATH.read_text(encoding="utf-8")
        cls.tree = ast.parse(cls.source)

    def test_rattle_scene_import_is_executable(self):
        imports = [
            alias.name
            for node in ast.walk(self.tree)
            if isinstance(node, ast.Import)
            for alias in node.names
        ]
        self.assertIn("rattle_scene", imports)

    def test_rattle_builder_is_registered_on_build_dictionary(self):
        registrations = []
        for node in ast.walk(self.tree):
            if not isinstance(node, ast.Assign):
                continue
            for target in node.targets:
                if (
                    isinstance(target, ast.Subscript)
                    and isinstance(target.value, ast.Name)
                    and target.value.id == "BUILD"
                    and isinstance(target.slice, ast.Constant)
                    and target.slice.value == "rattle"
                ):
                    registrations.append(node)
        self.assertEqual(len(registrations), 1)
        self.assertIn("rattle_scene", ast.unparse(registrations[0].value))

    def test_rattle_board_is_in_camera_focus_allowlist(self):
        self.assertIn('"photo", "clip", "rattle"', self.source)


if __name__ == "__main__":
    unittest.main()
