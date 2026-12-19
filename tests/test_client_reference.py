import gzip
import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from ai_assistant.client_reference import ClientReferenceCatalog, _bounded_contract_context

class ClientReferenceTests(unittest.TestCase):
    def test_load_and_rank_only_known_names(self):
        payload = {"source_file_count": 2, "roots": {"client": 2}, "modules": {
            "low": {"path": "client/low.py", "imports": [], "symbols": [], "imported_by_count": 0},
            "high": {"path": "client/high.py", "imports": ["BigWorld"], "symbols": [{"name": "run"}], "imported_by_count": 9},
        }}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "catalog.json.gz"
            with gzip.open(path, "wt", encoding="utf-8") as stream:
                json.dump(payload, stream)
            catalog = ClientReferenceCatalog(path)
            self.assertTrue(catalog.available)
            self.assertEqual(catalog.prioritize(["low", "not_loaded", "high"])[0], "high")
            self.assertEqual(len(catalog.planner_context(["high", "not_loaded"])), 2)

    def test_resource_metadata_is_exposed_in_catalog_summary(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "catalog.json.gz"
            payload = {
                "modules": {},
                "resources": [
                    {"path": "gui/layout.xml", "extension": ".xml", "bytes": 120},
                    {"path": "config/settings.json", "extension": ".json", "bytes": 80},
                    {"path": "textures/a.dds", "extension": ".dds", "bytes": 4096},
                ],
            }
            with gzip.open(path, "wt", encoding="utf-8") as stream:
                json.dump(payload, stream)
            catalog = ClientReferenceCatalog(path)
            self.assertTrue(catalog.available)
            self.assertEqual(catalog.summary()["resource_count"], 3)
            self.assertEqual(catalog.resources_by_extension, {".dds": 1, ".json": 1, ".xml": 1})

    def test_catalog_is_rejected_when_additional_reference_root_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "reference"
            root.mkdir()
            source = root / "layout.xml"
            source.write_text("<layout/>", encoding="utf-8")
            path = Path(tmp) / "catalog.json.gz"
            payload = {
                "schema_version": 6,
                "modules": {},
                "resources": [{"path": "layout.xml", "extension": ".xml", "bytes": 9}],
                "directory_sources": [ClientReferenceCatalog._root_fingerprint(root)],
            }
            with gzip.open(path, "wt", encoding="utf-8") as stream:
                json.dump(payload, stream)
            self.assertTrue(ClientReferenceCatalog(path, source_roots=[root]).available)
            source.write_text("<layout changed='yes'/>", encoding="utf-8")
            stale = ClientReferenceCatalog(path, source_roots=[root])
            self.assertFalse(stale.available)
            self.assertIn("stale", stale.error)

    def test_old_catalog_schema_is_rejected_for_configured_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            archive = root / "scripts.zip"
            archive.write_bytes(b"archive")
            stat = archive.stat()
            path = root / "catalog.json.gz"
            payload = {
                "schema_version": 5,
                "source_archive": {
                    "size_bytes": stat.st_size,
                    "mtime_ns": stat.st_mtime_ns,
                    "sha256": hashlib.sha256(b"archive").hexdigest(),
                },
                "modules": {},
                "resources": [],
            }
            with gzip.open(path, "wt", encoding="utf-8") as stream:
                json.dump(payload, stream)
            stale = ClientReferenceCatalog(path, archive)
            self.assertFalse(stale.available)
            self.assertIn("stale", stale.error)

    def test_missing_catalog_is_nonfatal(self):
        catalog = ClientReferenceCatalog("missing-catalog.json.gz")
        self.assertFalse(catalog.available)
        self.assertEqual(catalog.prioritize(["b", "a"]), ["a", "b"])

    def test_catalog_is_rejected_when_source_zip_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            archive = root / "scripts.zip"
            archive.write_bytes(b"first")
            stat = archive.stat()
            path = root / "catalog.json.gz"
            payload = {
                "schema_version": 6,
                "source_archive": {"size_bytes": stat.st_size, "mtime_ns": stat.st_mtime_ns, "sha256": hashlib.sha256(b"first").hexdigest()},
                "source_file_count": 1,
                "modules": {"Avatar": {"path": "client/Avatar.py"}},
            }
            with gzip.open(path, "wt", encoding="utf-8") as stream:
                json.dump(payload, stream)
            self.assertTrue(ClientReferenceCatalog(path, archive).available)
            archive.write_bytes(b"changed source archive")
            stale = ClientReferenceCatalog(path, archive)
            self.assertFalse(stale.available)
            self.assertEqual(stale.modules, {})
            self.assertIn("stale", stale.error)


    def test_planner_contract_context_is_bounded_by_category(self):
        payload = {
            "enums": [{"name": "State", "members": [{"name": str(i)} for i in range(100)]}],
            "command_maps": [{"name": "COMMANDS",
                              "literal_pairs": [{"key": i, "value": i} for i in range(100)]}],
            "relation_hints": [{"source": str(i)} for i in range(100)],
        }
        bounded = _bounded_contract_context(payload)
        self.assertEqual(len(bounded["enums"]), 1)
        self.assertEqual(len(bounded["enums"][0]["members"]), 24)
        self.assertEqual(len(bounded["command_maps"][0]["literal_pairs"]), 32)
        self.assertEqual(len(bounded["relation_hints"]), 32)


if __name__ == "__main__":
    unittest.main()
