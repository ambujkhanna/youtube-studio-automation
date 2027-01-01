import unittest
from voice_config import apply_dad_speed_floor


class DadSpeedFloorTests(unittest.TestCase):
    def test_full_variant_uses_faster_floor(self):
        voices = apply_dad_speed_floor({"DAD": ("am_michael", 0.95), "TEEN": ("af_heart", 1.08)}, "full")
        self.assertEqual(voices["DAD"], ("am_michael", 1.12))
        self.assertEqual(voices["TEEN"], ("af_heart", 1.08))

    def test_short_variant_uses_faster_floor(self):
        voices = apply_dad_speed_floor({"DAD": ("am_michael", 1.02)}, "short")
        self.assertEqual(voices["DAD"], ("am_michael", 1.14))

    def test_faster_episode_override_is_preserved(self):
        voices = apply_dad_speed_floor({"DAD": ("am_michael", 1.2, 1.5)}, "full")
        self.assertEqual(voices["DAD"], ("am_michael", 1.2, 1.5))

    def test_missing_dad_voice_gets_default(self):
        voices = apply_dad_speed_floor({"TEEN": ("af_heart", 1.08)}, "full")
        self.assertEqual(voices["DAD"], ("am_michael", 1.12))


if __name__ == "__main__":
    unittest.main()
