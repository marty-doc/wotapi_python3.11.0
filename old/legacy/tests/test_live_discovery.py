import tempfile
import unittest
from pathlib import Path

from ai_assistant.research_loop import parse_inventory_result
from ai_assistant.scan_state import load_or_create_state, save_state


class LiveDiscoveryTests(unittest.TestCase):
    def test_inventory_keeps_unloaded_candidates_separate(self):
        raw = repr({"loaded_module_names": ["sys", "pkg.loaded"],
                    "discovered_module_names": ["sys", "pkg.loaded", "pkg.unloaded"],
                    "module_candidates": [["pkg.unloaded", True, "FileFinder", "/game"]]})
        result = parse_inventory_result(raw)
        self.assertEqual(result["names"], ["sys", "pkg.loaded"])
        self.assertEqual(result["discovered_names"],
                         ["sys", "pkg.loaded", "pkg.unloaded"])
        self.assertEqual(result["module_candidates"][0][0], "pkg.unloaded")

    def test_changed_inventory_preserves_surviving_work_and_queues_new_names(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "state.json"
            save_state(path, {"inventory_fingerprint": "old", "pending": ["b"],
                              "inspected": ["a"], "unavailable": ["c"],
                              "completed": False})
            state = load_or_create_state(path, ["a", "b", "d"])
            self.assertEqual(state["inspected"], ["a"])
            self.assertEqual(state["pending"], ["b", "d"])
            self.assertEqual(state["unavailable"], [])
            self.assertTrue(state["inventory_reconciled"])

    def test_unchanged_inventory_retains_checkpoint(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "state.json"
            initial = load_or_create_state(path, ["a", "b"])
            initial["inspected"], initial["pending"] = ["a"], ["b"]
            save_state(path, initial)
            state = load_or_create_state(path, ["a", "b"])
            self.assertEqual(state["inspected"], ["a"])
            self.assertEqual(state["pending"], ["b"])


if __name__ == "__main__":
    unittest.main()
