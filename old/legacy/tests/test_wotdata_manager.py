import tempfile
import unittest
from pathlib import Path

from ai_assistant.store import EvidenceStore
from ai_assistant.wotdata_manager import WOTDataManager


class WOTDataManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.store = EvidenceStore(Path(self.temp.name) / "wotdata",
                                   max_file_bytes=4096, shard_bytes=512)
        self.manager = WOTDataManager(self.store, cache_records=2)

    def tearDown(self):
        self.store.close()
        self.temp.cleanup()

    def test_overview_reads_counts_without_payload_materialization(self):
        self.store.add("a", "lvl1_architecture", "repl", "payload A")
        self.store.add("b", "lvl4_modules", "repl", "payload B")
        overview = self.manager.overview()
        self.assertEqual(overview["total_records"], 2)
        self.assertEqual(overview["levels"][0]["id"], "lvl1_architecture")
        self.assertEqual(overview["levels"][0]["records"], 1)
        self.assertEqual(len(self.manager._cache), 0)

    def test_page_and_single_record_access_are_bounded(self):
        for index in range(5):
            self.store.add("id-%d" % index, "lvl4_modules", "repl",
                           "payload-%d" % index)
        page = self.manager.page("lvl4_modules", limit=2)
        self.assertEqual(len(page["items"]), 2)
        self.assertTrue(page["has_more"])
        self.assertLessEqual(len(self.manager._cache), 2)
        selected = self.manager.get("id-4")
        self.assertEqual(selected["response"], "payload-4")
        self.assertLessEqual(len(self.manager._cache), 2)

    def test_invalidating_cache_does_not_delete_persisted_evidence(self):
        self.store.add("stable", "lvl2_components", "repl", "kept")
        self.manager.get("stable")
        self.manager.invalidate("stable")
        self.assertIsNone(self.manager._cache.get("stable"))
        self.assertEqual(self.manager.get("stable")["response"], "kept")


if __name__ == "__main__":
    unittest.main()
