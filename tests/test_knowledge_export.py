import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tools.export_knowledge import export


class KnowledgeExportTests(unittest.TestCase):
    def test_export_creates_small_fixed_git_friendly_layout(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "wotdata"
            level = root / "lvl1_executable"
            level.mkdir(parents=True)
            record = {"id": "e1", "level": "lvl1_executable",
                      "created_utc": "2026-01-01T00:00:00+00:00",
                      "source": "probe", "response": "read-only"}
            (level / "evidence_000001.jsonl").write_text(
                json.dumps(record) + "\n", encoding="utf-8")
            ai = root / "ai_knowledge"
            ai.mkdir()
            (ai / "research_report.md").write_text("# Report\n", encoding="utf-8")
            (root / "_index").mkdir()
            (root / "_index" / "knowledge.sqlite3").write_bytes(b"private local index")
            output = Path(tmp) / "knowledge_base"
            manifest = export(root, output)
            self.assertEqual(manifest["file_count"], 2)
            self.assertTrue((output / "lvl1_executable" / "evidence_000001.jsonl").is_file())
            self.assertTrue((output / "research_report.md").is_file())
            self.assertFalse((output / "_index").exists())
            saved = json.loads((output / "knowledge_manifest.json").read_text())
            self.assertEqual(saved["file_count"], 2)
            self.assertTrue(all(item["bytes"] <= 48_000_000 for item in saved["files"]))


    def test_export_preserves_fact_generation_and_validates_checksum(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "wotdata"
            generation = root / "ai_knowledge" / "facts" / "generation_000001"
            generation.mkdir(parents=True)
            fact = {"subject": "BigWorld", "predicate": "exposes", "object": "Player",
                    "evidence_ids": ["e1"], "confidence": "verified", "rationale": "live REPL"}
            payload = (json.dumps(fact) + "\n").encode("utf-8")
            segment = generation / "facts_000001.jsonl"
            segment.write_bytes(payload)
            digest = hashlib.sha256(payload).hexdigest()
            fact_manifest = {"version": 1, "generation": 1, "files": ["facts_000001.jsonl"],
                             "records": 1, "total_bytes": len(payload), "sha256": digest}
            (generation / "manifest.json").write_text(json.dumps(fact_manifest), encoding="utf-8")
            facts_root = generation.parent
            (facts_root / "manifest.json").write_text(json.dumps(fact_manifest), encoding="utf-8")
            output = Path(tmp) / "knowledge_base"
            export(root, output)
            self.assertTrue((output / "facts" / "generation_000001" / "facts_000001.jsonl").is_file())
            self.assertTrue((output / "facts" / "generation_000001" / "manifest.json").is_file())
            self.assertTrue((output / "facts" / "manifest.json").is_file())
            segment.write_text(json.dumps({"tampered": True}) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                export(root, Path(tmp) / "bad_export")

    def test_export_accepts_more_than_two_but_rejects_over_sixteen_segments(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "wotdata"
            level = root / "lvl1_executable"
            level.mkdir(parents=True)
            for index in range(1, 4):
                (level / ("evidence_%06d.jsonl" % index)).write_text("", encoding="utf-8")
            output = Path(tmp) / "knowledge_base"
            manifest = export(root, output)
            self.assertEqual(manifest["levels"][0]["segments"], 3)
            self.assertEqual(manifest["file_count"], 3)

            for index in range(4, 18):
                (level / ("evidence_%06d.jsonl" % index)).write_text("", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "at most 16"):
                export(root, Path(tmp) / "too_many_segments")



if __name__ == "__main__":
    unittest.main()
