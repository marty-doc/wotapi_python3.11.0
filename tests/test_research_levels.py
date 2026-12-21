import unittest

from ai_assistant.research_levels import LEVEL_IDS, can_start, next_incomplete_level


class ResearchLevelGateTests(unittest.TestCase):
    def test_levels_are_ordered_and_exactly_eight(self):
        self.assertEqual(len(LEVEL_IDS), 8)
        self.assertEqual(LEVEL_IDS[0], "lvl1_architecture")
        self.assertEqual(LEVEL_IDS[-1], "lvl8_implementation")

    def test_only_first_incomplete_level_can_start(self):
        statuses = {}
        self.assertEqual(next_incomplete_level(statuses), "lvl1_architecture")
        self.assertTrue(can_start("lvl1_architecture", statuses))
        self.assertFalse(can_start("lvl2_components", statuses))
        statuses["lvl1_architecture"] = "complete"
        self.assertEqual(next_incomplete_level(statuses), "lvl2_components")
        self.assertTrue(can_start("lvl2_components", statuses))
        self.assertFalse(can_start("lvl3_packages", statuses))

    def test_failed_or_running_level_does_not_unlock_next(self):
        statuses = {"lvl1_architecture": "failed"}
        self.assertFalse(can_start("lvl2_components", statuses))
        statuses["lvl1_architecture"] = "running"
        self.assertFalse(can_start("lvl2_components", statuses))
        statuses["lvl1_architecture"] = "complete"
        self.assertTrue(can_start("lvl2_components", statuses))

    def test_all_levels_complete_returns_none(self):
        statuses = dict((level, "complete") for level in LEVEL_IDS)
        self.assertIsNone(next_incomplete_level(statuses))


if __name__ == "__main__":
    unittest.main()
