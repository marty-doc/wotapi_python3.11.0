"""Tests for source-aware WOTDATA record schemas and storage."""
import tempfile
import unittest

from include.wotdata_schema import (
    make_entity, make_evidence, make_relation,
    validate_entity, validate_evidence, validate_relation,
)
from include.wotdata_manager import WOTDataManager


class WOTDataSchemaTests(unittest.TestCase):

    def test_entity_identity_is_source_independent(self):
        first = make_entity("Class", "gui.Foo", "lvl5_types")
        second = make_entity("class", "gui.Foo", "lvl5_types", metadata={"x": 1})
        self.assertEqual(first["id"], second["id"])
        self.assertEqual(validate_entity(first), first)

    def test_evidence_is_separate_and_source_aware(self):
        entity = make_entity("module", "gui", "lvl4_modules")
        local = make_evidence(
            entity["id"], {"kind": "local_static", "path": "scripts/gui.py"},
            {"name": "python_worker", "version": "1"},
            "lvl4_modules", data={"imports": ["os"]}, scan_run_id="run-1")
        runtime = make_evidence(
            entity["id"], {"kind": "live_repl", "runtime": "Python 2.7"},
            {"name": "repl_probe", "version": "1"},
            "lvl4_modules", data={"loaded": True}, scan_run_id="run-2")
        self.assertNotEqual(local["id"], runtime["id"])
        self.assertEqual(validate_evidence(local), local)

    def test_evidence_validator_rejects_tampered_identity(self):
        entity = make_entity("module", "gui", "lvl4_modules")
        evidence = make_evidence(
            entity["id"], {"kind": "local_static", "path": "scripts/gui.py"},
            {"name": "python_worker", "version": "1"}, "lvl4_modules")
        evidence["entity_id"] = "entity:module:changed"
        with self.assertRaises(ValueError):
            validate_evidence(evidence)

    def test_relation_identity_does_not_depend_on_evidence(self):
        first = make_relation("entity:a", "entity:b", "imports", "lvl4_modules",
                              ["evidence:1"])
        second = make_relation("entity:a", "entity:b", "imports", "lvl4_modules",
                               ["evidence:2"])
        self.assertEqual(first["id"], second["id"])
        self.assertEqual(validate_relation(first), first)

    def test_typed_records_are_stored_in_existing_level_shards(self):
        with tempfile.TemporaryDirectory() as root:
            store = WOTDataManager(root)
            store.initialize()
            entity = make_entity("module", "gui", "lvl4_modules")
            evidence = make_evidence(
                entity["id"], {"kind": "local_static", "path": "scripts/gui.py"},
                {"name": "python_worker", "version": "1"}, "lvl4_modules")
            relation = make_relation(
                entity["id"], "entity:package:gui", "member_of",
                "lvl4_modules", [evidence["id"]])
            self.assertEqual(store.store_entity(entity)["operation"], "insert")
            self.assertEqual(store.store_evidence(evidence)["operation"], "insert")
            self.assertEqual(store.store_relation(relation)["operation"], "insert")
            saved_entity = store.get_record(entity["id"], ["lvl4_modules"])
            saved_evidence = store.get_record(evidence["id"], ["lvl4_modules"])
            saved_relation = store.get_record(relation["id"], ["lvl4_modules"])
            self.assertEqual(saved_entity["record"]["record_type"], "Entity")
            self.assertEqual(saved_evidence["record"]["record_type"], "Evidence")
            self.assertEqual(saved_relation["record"]["record_type"], "Relation")
            store.close()

    def test_relation_store_merges_evidence_ids(self):
        with tempfile.TemporaryDirectory() as root:
            store = WOTDataManager(root)
            store.initialize()
            relation = make_relation("entity:a", "entity:b", "imports",
                                     "lvl4_modules", ["evidence:1"])
            store.store_relation(relation)
            updated = dict(relation, evidence_ids=["evidence:2"])
            result = store.store_relation(updated)
            saved = store.get_record(relation["id"], ["lvl4_modules"])["record"]
            self.assertEqual(result["operation"], "update")
            self.assertEqual(saved["evidence_ids"], ["evidence:1", "evidence:2"])
            store.close()


if __name__ == "__main__":
    unittest.main()
