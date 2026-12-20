import tempfile
import unittest
from pathlib import Path

from ai_assistant.scan_state import load_or_create_state, save_state
from ai_assistant.knowledge_quality import validate_fact, merge_fact_records


class ScanStateTests(unittest.TestCase):
    def test_checkpoint_round_trip_and_inventory_invalidation(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "state.json"
            state = load_or_create_state(path, ["sys", "BigWorld"])
            state["pending"] = ["BigWorld"]
            state["inspected"] = ["sys"]
            save_state(path, state)
            restored = load_or_create_state(path, ["BigWorld", "sys"])
            self.assertEqual(restored["pending"], ["BigWorld"])
            self.assertEqual(restored["inspected"], ["sys"])
            fresh = load_or_create_state(path, ["sys", "BigWorld", "ResMgr"])
            self.assertEqual(fresh["pending"], ["BigWorld", "ResMgr"])
            self.assertEqual(fresh["inspected"], ["sys"])

    def test_inconsistent_checkpoint_partition_is_rebuilt(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "state.json"
            state = load_or_create_state(path, ["sys", "BigWorld"])
            state["pending"] = ["sys"]
            state["inspected"] = ["sys"]
            save_state(path, state)
            rebuilt = load_or_create_state(path, ["sys", "BigWorld"])
            self.assertEqual(set(rebuilt["pending"]), {"sys", "BigWorld"})
            self.assertEqual(rebuilt["inspected"], [])

    def test_corrupt_checkpoint_is_rebuilt(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "state.json"
            path.write_text("{broken", encoding="utf-8")
            state = load_or_create_state(path, ["sys"])
            self.assertEqual(state["pending"], ["sys"])


class KnowledgeQualityTests(unittest.TestCase):
    def test_rejects_uncited_and_unknown_evidence(self):
        fact = {"subject": "BigWorld", "predicate": "loaded", "object": "yes",
                "evidence_ids": ["not-in-batch"], "confidence": "verified"}
        self.assertIsNone(validate_fact(fact, {"valid"}, {"valid"}))

    def test_static_only_claim_cannot_be_verified(self):
        fact = {"subject": "BigWorld", "predicate": "has", "object": "API",
                "evidence_ids": ["static"], "confidence": "verified"}
        result = validate_fact(fact, {"static"}, set())
        self.assertEqual(result["confidence"], "supported")

    def test_equivalent_facts_merge_evidence_ids(self):
        a = {"subject": "BigWorld", "predicate": "loaded", "object": "yes",
             "evidence_ids": ["a"], "confidence": "supported"}
        b = dict(a, evidence_ids=["b"], confidence="verified")
        merged = merge_fact_records([a], [b])
        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0]["evidence_ids"], ["a", "b"])
        self.assertEqual(merged[0]["confidence"], "verified")


if __name__ == "__main__":
    unittest.main()
