import gzip
import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from ai_assistant.client_reference import ClientReferenceCatalog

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


if __name__ == "__main__":
    unittest.main()
