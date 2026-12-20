import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from ai_assistant.knowledge_engine import KnowledgeEngine


class _EmptyFactStore:
    def read_all(self):
        return []


class ReadableExportJsonlTests(unittest.TestCase):
    def test_export_reads_response_from_jsonl_using_sqlite_offsets(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            index = root / "_index"
            index.mkdir()
            shard_dir = root / "lvl4_python_client"
            shard_dir.mkdir()
            response = repr({
                "module": "gui.example",
                "status": "ok",
                "count": 2,
                "symbols": ["Controller", "create_view"],
                "details": [{"name": "Controller"}],
            })
            record = {
                "id": "module-evidence-1",
                "level": "lvl4_python_client",
                "source": "module-inspection:gui.example",
                "response": response,
            }
            payload = (json.dumps(record) + "\n").encode("utf-8")
            shard = shard_dir / "evidence_000001.jsonl"
            shard.write_bytes(payload)

            db = sqlite3.connect(str(index / "knowledge.sqlite3"))
            db.execute(
                "CREATE TABLE evidence("
                "id TEXT PRIMARY KEY, level TEXT, created_utc TEXT, source TEXT, "
                "content_hash TEXT, file_path TEXT, byte_offset INTEGER, byte_length INTEGER)"
            )
            db.execute(
                "INSERT INTO evidence VALUES(?,?,?,?,?,?,?,?)",
                (record["id"], record["level"], "2026-12-19T00:00:00Z",
                 record["source"], "hash", "lvl4_python_client/evidence_000001.jsonl",
                 0, len(payload)),
            )
            db.commit()
            db.close()

            engine = object.__new__(KnowledgeEngine)
            engine.root = root
            engine.fact_store = _EmptyFactStore()
            messages = []
            engine.log = messages.append

            result = engine.export_readable()

            self.assertEqual(result["files"], 5)
            self.assertEqual(result["topics"], 1)
            output = json.loads(
                (root / "knowledge" / "lvl4_python_client.json").read_text(encoding="utf-8")
            )
            topic = next(item for item in output["topics"] if item["title"] == "gui.example")
            self.assertEqual(topic["runtime_observations"][0]["evidence_ids"],
                             ["module-evidence-1"])
            self.assertTrue(any("обновлена" in message for message in messages))

    def test_export_skips_corrupt_jsonl_record_without_aborting(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            index = root / "_index"
            index.mkdir()
            shard_dir = root / "lvl2_native_engine"
            shard_dir.mkdir()
            payload = b"{broken json}\n"
            shard = shard_dir / "evidence_000001.jsonl"
            shard.write_bytes(payload)
            db = sqlite3.connect(str(index / "knowledge.sqlite3"))
            db.execute(
                "CREATE TABLE evidence("
                "id TEXT PRIMARY KEY, level TEXT, created_utc TEXT, source TEXT, "
                "content_hash TEXT, file_path TEXT, byte_offset INTEGER, byte_length INTEGER)"
            )
            db.execute(
                "INSERT INTO evidence VALUES(?,?,?,?,?,?,?,?)",
                ("bad-record", "lvl2_native_engine", "", "native-module:BigWorld",
                 "hash", "lvl2_native_engine/evidence_000001.jsonl", 0, len(payload)),
            )
            db.commit()
            db.close()

            engine = object.__new__(KnowledgeEngine)
            engine.root = root
            engine.fact_store = _EmptyFactStore()
            messages = []
            engine.log = messages.append

            result = engine.export_readable()

            self.assertEqual(result["files"], 5)
            self.assertEqual(result["topics"], 0)
            self.assertTrue(any("cannot read evidence bad-record" in message
                                for message in messages))



    def test_export_reads_multiple_records_and_reports_progress(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            index = root / "_index"
            index.mkdir()
            db = sqlite3.connect(str(index / "knowledge.sqlite3"))
            db.execute(
                "CREATE TABLE evidence("
                "id TEXT PRIMARY KEY, level TEXT, created_utc TEXT, source TEXT, "
                "content_hash TEXT, file_path TEXT, byte_offset INTEGER, byte_length INTEGER)"
            )
            records = [
                ("module-evidence-a", "lvl4_python_client", "module-inspection:gui.alpha",
                 {"module": "gui.alpha", "status": "ok", "count": 1, "symbols": ["A"]}),
                ("module-evidence-b", "lvl4_python_client", "module-inspection:gui.beta",
                 {"module": "gui.beta", "status": "ok", "count": 1, "symbols": ["B"]}),
            ]
            shard_dir = root / "lvl4_python_client"
            shard_dir.mkdir()
            payload = b""
            offsets = []
            for evidence_id, level, source, response in records:
                line = (json.dumps({
                    "id": evidence_id, "level": level, "source": source,
                    "response": repr(response),
                }) + "\n").encode("utf-8")
                offsets.append((evidence_id, level, source, len(payload), len(line)))
                payload += line
            (shard_dir / "evidence_000001.jsonl").write_bytes(payload)
            for evidence_id, level, source, offset, length in offsets:
                db.execute("INSERT INTO evidence VALUES(?,?,?,?,?,?,?,?)",
                           (evidence_id, level, "", source, "hash", 
                            "lvl4_python_client/evidence_000001.jsonl", offset, length))
            db.commit()
            db.close()

            engine = object.__new__(KnowledgeEngine)
            engine.root = root
            engine.fact_store = _EmptyFactStore()
            messages = []
            engine.log = messages.append
            result = engine.export_readable()

            self.assertEqual(result["topics"], 2)
            self.assertTrue(any("processed=2/2" in message
                                for message in messages))
            output = json.loads(
                (root / "knowledge" / "lvl4_python_client.json").read_text(encoding="utf-8")
            )
            self.assertEqual(
                {item["title"] for item in output["topics"]},
                {"gui.alpha", "gui.beta"},
            )


    def test_export_reuses_parsed_observation_cache_without_reading_jsonl_again(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            index = root / "_index"
            index.mkdir()
            shard_dir = root / "lvl4_python_client"
            shard_dir.mkdir()
            response = repr({
                "module": "gui.cached", "status": "ok", "count": 2,
                "symbols": ["cached_symbol", "cached_method"],
            })
            record = {
                "id": "cached-evidence", "level": "lvl4_python_client",
                "source": "module-inspection:gui.cached", "response": response,
            }
            payload = (json.dumps(record) + "\n").encode("utf-8")
            shard = shard_dir / "evidence_000001.jsonl"
            shard.write_bytes(payload)
            db = sqlite3.connect(str(index / "knowledge.sqlite3"))
            db.execute(
                "CREATE TABLE evidence(id TEXT PRIMARY KEY, level TEXT, created_utc TEXT, "
                "source TEXT, content_hash TEXT, file_path TEXT, byte_offset INTEGER, byte_length INTEGER)"
            )
            db.execute("INSERT INTO evidence VALUES(?,?,?,?,?,?,?,?)", (
                record["id"], record["level"], "", record["source"], "stable-hash",
                "lvl4_python_client/evidence_000001.jsonl", 0, len(payload)))
            db.commit()
            db.close()
            engine = object.__new__(KnowledgeEngine)
            engine.root = root
            engine.fact_store = _EmptyFactStore()
            messages = []
            engine.log = messages.append
            first = engine.export_readable()
            self.assertEqual(first["topics"], 1)
            self.assertTrue(any("cache_misses=1" in message for message in messages))

            # Same evidence hash means the parsed summary is reusable even if the
            # large original transcript is no longer readable during this export.
            shard.write_bytes(b"deliberately unavailable after cache warm-up")
            messages[:] = []
            second = engine.export_readable()
            self.assertEqual(second["topics"], 1)
            self.assertTrue(any("cache_hits=1 cache_misses=0 bytes_read=0" in message
                                for message in messages))
            output = json.loads((root / "knowledge" / "lvl4_python_client.json").read_text(
                encoding="utf-8"))
            topic = next(item for item in output["topics"] if item["title"] == "gui.cached")
            self.assertEqual(topic["runtime_observations"][0]["symbols_preview"],
                             ["cached_symbol", "cached_method"])

    def test_export_cache_is_invalidated_when_evidence_hash_changes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            index = root / "_index"
            index.mkdir()
            shard_dir = root / "lvl4_python_client"
            shard_dir.mkdir()
            record = {
                "id": "changing-evidence", "level": "lvl4_python_client",
                "source": "module-inspection:gui.old",
                "response": repr({"module": "gui.old", "status": "ok", "count": 0, "symbols": []}),
            }
            payload = (json.dumps(record) + "\n").encode("utf-8")
            shard = shard_dir / "evidence_000001.jsonl"
            shard.write_bytes(payload)
            db = sqlite3.connect(str(index / "knowledge.sqlite3"))
            db.execute(
                "CREATE TABLE evidence(id TEXT PRIMARY KEY, level TEXT, created_utc TEXT, "
                "source TEXT, content_hash TEXT, file_path TEXT, byte_offset INTEGER, byte_length INTEGER)"
            )
            db.execute("INSERT INTO evidence VALUES(?,?,?,?,?,?,?,?)", (
                record["id"], record["level"], "", record["source"], "hash-v1",
                "lvl4_python_client/evidence_000001.jsonl", 0, len(payload)))
            db.commit()
            db.close()
            engine = object.__new__(KnowledgeEngine)
            engine.root = root
            engine.fact_store = _EmptyFactStore()
            engine.log = lambda _message: None
            engine.export_readable()

            changed_record = {
                "id": "changing-evidence", "level": "lvl4_python_client",
                "source": "module-inspection:gui.new",
                "response": repr({"module": "gui.new", "status": "ok", "count": 1,
                                  "symbols": ["new_symbol"]}),
            }
            changed_payload = (json.dumps(changed_record) + "\n").encode("utf-8")
            shard.write_bytes(changed_payload)
            db = sqlite3.connect(str(index / "knowledge.sqlite3"))
            db.execute("UPDATE evidence SET content_hash=?,source=?,byte_length=? WHERE id=?",
                       ("hash-v2", changed_record["source"], len(changed_payload),
                        record["id"]))
            db.commit()
            db.close()
            messages = []
            engine.log = messages.append
            result = engine.export_readable()
            self.assertEqual(result["topics"], 2)
            output = json.loads((root / "knowledge" / "lvl4_python_client.json").read_text(
                encoding="utf-8"))
            topic = next(item for item in output["topics"] if item["title"] == "gui.new")
            self.assertEqual(topic["runtime_observations"][0]["symbols_preview"], ["new_symbol"])
            self.assertTrue(any("cache_hits=0 cache_misses=1" in message
                                for message in messages))

if __name__ == "__main__":
    unittest.main()
