import json
import tempfile
import unittest
from pathlib import Path

from ai_assistant.store import EvidenceStore


class EvidenceStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "wotdata"
        self.store = EvidenceStore(self.root, max_file_bytes=4096, shard_bytes=512)

    def tearDown(self):
        try:
            self.store.close()
        except Exception:
            pass
        self.temp.cleanup()

    def test_add_and_duplicate_do_not_append_twice(self):
        first = self.store.add("same-id", "lvl1_executable", "print(1)", "ok")
        second = self.store.add("same-id", "lvl1_executable", "print(1)", "ok")
        self.assertEqual(first["file_path"], second["file_path"])
        self.assertEqual(len(self.store.recent(10)), 1)
        lines = Path(first["file_path"]).read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(lines), 1)
        self.assertEqual(json.loads(lines[0])["id"], "same-id")

    def test_shards_rotate_without_overwriting_previous_files(self):
        store = EvidenceStore(self.root / "rotation", max_file_bytes=4096,
                              shard_bytes=300, max_shards_per_level=4)
        for index in range(3):
            store.add("id-%d" % index, "lvl2_native_engine",
                      "source-%d" % index, "x" * 70)
        folder = self.root / "rotation" / "lvl2_native_engine"
        shards = sorted(folder.glob("evidence_*.jsonl"))
        self.assertEqual(len(shards), 3)
        self.assertEqual(len({p.name for p in shards}), len(shards))
        self.assertEqual(len(store.recent(20)), 3)
        store.close()

    def test_manifest_is_written_and_stats_are_bounded_metadata(self):
        self.store.add("manifest-id", "lvl3_python_runtime", "probe", "ok")
        stats = self.store.stats()
        self.assertEqual(stats["records"], 1)
        self.assertEqual(stats["levels"]["lvl3_python_runtime"]["files"], 1)
        self.store.close()
        manifest = json.loads((self.root / "_index" / "storage_manifest.json").read_text())
        self.assertEqual(manifest["version"], 1)
        self.assertTrue(manifest["shards"])

    def test_recovery_replays_jsonl_tail_after_uncheckpointed_append(self):
        record = {"id": "recovered", "level": "lvl4_python_client",
                  "created_utc": "2026-01-01T00:00:00+00:00",
                  "source": "recovery-test", "response": "saved"}
        path = self.root / "lvl4_python_client" / "evidence_000001.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(record) + "\n", encoding="utf-8")
        self.store.close()
        self.store = EvidenceStore(self.root, max_file_bytes=4096, shard_bytes=512)
        rows = self.store.recent(10, "lvl4_python_client")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["id"], "recovered")

    def test_deleted_sqlite_index_is_rebuilt_from_jsonl(self):
        self.store.add("rebuild-me", "lvl5_data_resources", "probe", "metadata")
        self.store.close()
        db_path = self.root / "_index" / "knowledge.sqlite3"
        for suffix in ("", "-wal", "-shm"):
            candidate = Path(str(db_path) + suffix)
            if candidate.exists():
                candidate.unlink()
        self.store = EvidenceStore(self.root, max_file_bytes=4096, shard_bytes=512)
        self.assertEqual(self.store.recent(10)[0]["id"], "rebuild-me")


    def test_segment_count_is_not_artificially_bounded(self):
        store = EvidenceStore(self.root / "unbounded-segments", max_file_bytes=4096,
                              shard_bytes=512, max_shards_per_level=1)
        try:
            for index in range(8):
                store.add("unbounded-%d" % index, "lvl1_architecture",
                          "probe", "x" * 100)
            files = list((self.root / "unbounded-segments" /
                          "lvl1_architecture").glob("evidence_*.jsonl"))
            self.assertGreater(len(files), 1)
            self.assertEqual(len(store.recent(20, "lvl1_architecture")), 8)
        finally:
            store.close()

    def test_existing_segments_above_old_limit_can_still_accept_append(self):
        root = self.root / "legacy-over-limit"
        store = EvidenceStore(root, max_file_bytes=4096, shard_bytes=512,
                              max_shards_per_level=1)
        try:
            store.add("legacy-1", "lvl4_python_client", "probe-1", "x" * 80)
            # Simulate an older installation that already has two segments.
            folder = root / "lvl4_python_client"
            second = folder / "evidence_000002.jsonl"
            record = {"id": "legacy-2", "level": "lvl4_python_client",
                      "created_utc": "2026-01-01T00:00:00+00:00",
                      "source": "probe-2", "response": "y" * 80}
            second.write_text(json.dumps(record) + "\n", encoding="utf-8")
            store.close()
            store = EvidenceStore(root, max_file_bytes=4096, shard_bytes=512,
                                  max_shards_per_level=1)
            # The active second segment has room, so append must work even
            # though the legacy segment count is already above the configured cap.
            saved = store.add("legacy-3", "lvl4_python_client", "probe-3", "z" * 80)
            self.assertEqual(Path(saved["file_path"]).name, "evidence_000002.jsonl")
            self.assertEqual(len(store.recent(10, "lvl4_python_client")), 3)
        finally:
            store.close()

    def test_record_larger_than_target_segment_is_rejected(self):
        store = EvidenceStore(self.root / "oversized", max_file_bytes=4096,
                              shard_bytes=128, max_shards_per_level=1)
        with self.assertRaisesRegex(ValueError, "segment target"):
            store.add("large", "lvl1_executable", "probe", "x" * 500)
        self.assertEqual(store.stats()["records"], 0)
        store.close()

    def test_page_after_uses_stable_insertion_cursor(self):
        paged = EvidenceStore(self.root / "paged", max_file_bytes=8192, shard_bytes=4096)
        try:
            for index in range(5):
                paged.add("page-%d" % index, "lvl1_executable", "probe", str(index))
            first, cursor = paged.page_after(0, 2)
            second, next_cursor = paged.page_after(cursor, 2)
            third, final_cursor = paged.page_after(next_cursor, 2)
            self.assertEqual([row["id"] for row in first], ["page-0", "page-1"])
            self.assertEqual([row["id"] for row in second], ["page-2", "page-3"])
            self.assertEqual([row["id"] for row in third], ["page-4"])
            self.assertEqual(paged.page_after(final_cursor, 2), ([], final_cursor))
        finally:
            paged.close()

    def test_static_reference_material_is_rejected_from_evidence_store(self):
        for source in ("static-client-reference-catalog",
                       "catalog-context:batch-1",
                       "python-source-module:BigWorld"):
            with self.assertRaisesRegex(ValueError, "not REPL evidence"):
                self.store.add("static-" + str(len(source)), "lvl4_python_client",
                               source, "static metadata")

    def test_legacy_static_reference_rows_are_hidden_from_knowledge_reads(self):
        self.store.add("runtime-row", "lvl4_python_client", "module-inspection:BigWorld",
                       "{'module': 'BigWorld'}")
        path = self.root / "lvl4_python_client" / "evidence_000001.jsonl"
        legacy = {"id": "legacy-static", "level": "lvl4_python_client",
                  "created_utc": "2026-12-18T00:00:00+00:00",
                  "source": "catalog-context:batch-1",
                  "response": "{'module': 'Avatar', 'symbols': ['move']}"}
        with path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(legacy) + "\n")
        self.store.close()
        self.store = EvidenceStore(self.root, max_file_bytes=4096, shard_bytes=512)
        self.assertEqual([row["id"] for row in self.store.recent(20)],
                         ["runtime-row"])
        rows, cursor = self.store.page_after(0, 20)
        self.assertEqual([row["id"] for row in rows], ["runtime-row"])
        self.assertGreater(cursor, 0)

    def test_stats_separates_legacy_reference_rows_from_knowledge_evidence(self):
        self.store.add("runtime-stats", "lvl4_python_client", "module-inspection:X", "runtime")
        path = self.root / "lvl4_python_client" / "evidence_000001.jsonl"
        legacy = {"id": "legacy-stats", "level": "lvl4_python_client",
                  "created_utc": "2026-12-18T00:00:00+00:00",
                  "source": "static-client-reference-catalog", "response": "{}"}
        with path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(legacy) + "\n")
        self.store.close()
        self.store = EvidenceStore(self.root, max_file_bytes=4096, shard_bytes=512)
        stats = self.store.stats()
        self.assertEqual(stats["records"], 1)
        self.assertEqual(stats["stored_records_total"], 2)
        self.assertEqual(stats["reference_only_records"], 1)

    def test_invalid_level_is_rejected(self):
        with self.assertRaises(ValueError):
            self.store.add("bad", "lvl0", "x", "y")



    def test_canonical_eight_levels_and_lazy_pages(self):
        from ai_assistant.store import CANONICAL_LEVELS
        self.assertEqual(len(CANONICAL_LEVELS), 8)
        for index in range(5):
            self.store.add("lazy-%d" % index, "lvl4_modules", "repl-module",
                           "payload-%d" % index)
        first, cursor = self.store.page_level("lvl4_modules", 0, 2)
        second, next_cursor = self.store.page_level("lvl4_modules", cursor, 2)
        third, final_cursor = self.store.page_level("lvl4_modules", next_cursor, 2)
        self.assertEqual(len(first), 2)
        self.assertEqual(len(second), 2)
        self.assertEqual(len(third), 1)
        self.assertEqual(self.store.get(first[0]["id"])["id"], first[0]["id"])
        self.assertEqual(self.store.level_summary()["lvl4_modules"]["records"], 5)

    def test_segment_count_setting_is_ignored_for_compatibility(self):
        store = EvidenceStore(self.root / "compat", max_file_bytes=4096,
                              shard_bytes=512, max_shards_per_level=1)
        try:
            self.assertIsNone(store.max_shards_per_level)
            for index in range(8):
                store.add("compat-%d" % index, "lvl4_modules", "probe", "x" * 100)
            self.assertEqual(len(store.recent(20, "lvl4_modules")), 8)
        finally:
            store.close()


if __name__ == "__main__":
    unittest.main()
