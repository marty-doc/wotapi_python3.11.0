import json
import shutil
import tempfile
import unittest
from pathlib import Path

from ai_assistant.fact_store import FactStore


class FactStoreTests(unittest.TestCase):
    def test_manifest_rejects_duplicate_or_unsafe_segment_names(self):
        base = {"version": 1, "generation": 1, "records": 0,
                "files": [], "sha256": "0" * 64}
        duplicate = dict(base, files=["facts_000001.jsonl", "facts_000001.jsonl"])
        unsafe = dict(base, files=["../facts_000001.jsonl"])
        self.assertFalse(FactStore._valid_manifest(duplicate))
        self.assertFalse(FactStore._valid_manifest(unsafe))

    def test_manifest_rejects_invalid_generation_and_checksum(self):
        base = {"version": 1, "generation": 1, "records": 1,
                "files": ["facts_000001.jsonl"], "sha256": "0" * 64}
        self.assertFalse(FactStore._valid_manifest(dict(base, generation=True)))
        self.assertFalse(FactStore._valid_manifest(dict(base, generation=0)))
        self.assertFalse(FactStore._valid_manifest(dict(base, sha256="../bad")))

    def test_manifest_rejects_inconsistent_empty_and_nonempty_generations(self):
        empty = {"version": 1, "generation": 1, "records": 0,
                 "files": [], "total_bytes": 0, "sha256": "0" * 64}
        nonempty_without_files = dict(empty, records=1)
        files_without_records = dict(
            empty, files=["facts_000001.jsonl"], sha256="0" * 64)
        too_many_files = dict(
            empty, records=1,
            files=["facts_000001.jsonl", "facts_000002.jsonl",
                   "facts_000003.jsonl"], sha256="0" * 64)
        nonsequential_files = dict(
            empty, records=1, files=["facts_000002.jsonl"], sha256="0" * 64)
        invalid_size = dict(
            empty, records=1, files=["facts_000001.jsonl"],
            total_bytes=-1, sha256="0" * 64)
        for manifest in (nonempty_without_files, files_without_records,
                         too_many_files, nonsequential_files, invalid_size):
            self.assertFalse(FactStore._valid_manifest(manifest))
        self.assertTrue(FactStore._valid_manifest(empty))

    def test_generation_rejects_symlinked_fact_segments(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "facts"
            generation = root / "generation_000001"
            generation.mkdir(parents=True)
            external = Path(tmp) / "outside.jsonl"
            payload = b'{"subject":"outside"}\\n'
            external.write_bytes(payload)
            segment = generation / "facts_000001.jsonl"
            try:
                segment.symlink_to(external)
            except (OSError, NotImplementedError):
                self.skipTest("symlinks are unavailable on this platform")
            manifest = {
                "version": 1, "generation": 1, "records": 1,
                "files": ["facts_000001.jsonl"], "total_bytes": len(payload),
                "sha256": FactStore._hash_files(Path(tmp), ["outside.jsonl"]),
            }
            self.assertTrue(FactStore._valid_manifest(manifest))
            self.assertFalse(FactStore._generation_is_intact(generation, manifest))

    def test_segments_are_bounded_and_generation_switch_is_atomic(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "facts"
            store = FactStore(root, max_file_bytes=4096, shard_bytes=180)
            facts = [{"subject": "S%d" % i, "predicate": "p", "object": "x" * 70}
                     for i in range(2)]
            manifest = store.replace_all(facts)
            self.assertEqual(manifest["records"], len(facts))
            active = root / ("generation_%06d" % manifest["generation"])
            paths = [active / name for name in manifest["files"]]
            self.assertGreater(len(paths), 1)
            self.assertTrue(all(path.stat().st_size <= 4096 for path in paths))
            self.assertEqual(store.read_all(), facts)

            store.replace_all(facts[:2])
            self.assertEqual(store.read_all(), facts[:2])
            generations = [p for p in root.iterdir()
                           if p.is_dir() and p.name.startswith("generation_")]
            self.assertEqual(len(generations), 1)

    def test_legacy_facts_jsonl_is_migrated_on_replace(self):
        with tempfile.TemporaryDirectory() as tmp:
            ai_root = Path(tmp) / "ai_knowledge"
            ai_root.mkdir()
            legacy = ai_root / "facts.jsonl"
            fact = {"subject": "Legacy", "predicate": "is", "object": "preserved"}
            legacy.write_text(json.dumps(fact) + "\n", encoding="utf-8")
            store = FactStore(ai_root / "facts", max_file_bytes=4096, shard_bytes=180)
            self.assertEqual(store.read_all(), [fact])
            store.replace_all(store.read_all())
            self.assertFalse(legacy.exists())
            self.assertEqual(store.read_all(), [fact])


    def test_generation_manifest_recovers_lost_top_level_pointer(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "facts"
            store = FactStore(root, max_file_bytes=4096, shard_bytes=180)
            facts = [{"subject": "A", "predicate": "has", "object": "evidence"}]
            manifest = store.replace_all(facts)
            (root / "manifest.json").unlink()
            recovered = FactStore(root, max_file_bytes=4096, shard_bytes=180)
            self.assertEqual(recovered.manifest["generation"], manifest["generation"])
            self.assertEqual(recovered.read_all(), facts)

    def test_recovery_ignores_corrupt_newest_generation_and_preserves_valid_backup(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "facts"
            store = FactStore(root, max_file_bytes=4096, shard_bytes=180)
            original = [{"subject": "Original", "predicate": "is", "object": "intact"}]
            store.replace_all(original)
            backup = Path(tmp) / "generation_000001_backup"
            shutil.copytree(root / "generation_000001", backup)

            newer = [{"subject": "Newer", "predicate": "is", "object": "corrupt"}]
            store.replace_all(newer)
            shutil.copytree(backup, root / "generation_000001")
            active = root / "generation_000002"
            segment = active / "facts_000001.jsonl"
            segment.write_text('{"subject":"tampered"}\\n', encoding="utf-8")
            (root / "manifest.json").unlink()

            recovered = FactStore(root, max_file_bytes=4096, shard_bytes=180)
            self.assertEqual(recovered.manifest["generation"], 1)
            self.assertEqual(recovered.read_all(), original)
            self.assertFalse(active.exists())


    def test_fact_segment_count_is_hard_bounded_and_previous_generation_survives(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "facts"
            store = FactStore(root, max_file_bytes=4096, shard_bytes=200, max_shards=1)
            original = [{"subject": "Original", "predicate": "is", "object": "retained"}]
            store.replace_all(original)
            too_many = [
                {"subject": "S%d" % i, "predicate": "p", "object": "x" * 100}
                for i in range(4)
            ]
            with self.assertRaisesRegex(RuntimeError, "capacity reached"):
                store.replace_all(too_many)
            self.assertEqual(store.read_all(), original)
            self.assertEqual(store.manifest["generation"], 1)

    def test_oversized_fact_does_not_publish_generation(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = FactStore(Path(tmp) / "facts", max_file_bytes=100, shard_bytes=80)
            with self.assertRaises(ValueError):
                store.replace_all([{"subject": "x" * 200}])
            self.assertEqual(store.manifest["generation"], 0)
            self.assertFalse(store.manifest_path.exists())


if __name__ == "__main__":
    unittest.main()
