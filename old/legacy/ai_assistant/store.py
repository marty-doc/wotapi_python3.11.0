"""JSONL evidence source with a compact, rebuildable offset-only SQLite index."""
from __future__ import annotations
import datetime as dt
import hashlib
import json
import os
import re
import sqlite3
import threading
from pathlib import Path

REFERENCE_ONLY_SOURCE_EXACT = frozenset(("static-client-reference-catalog",))
REFERENCE_ONLY_SOURCE_PREFIXES = ("catalog-context:", "python-source-module:")


def is_reference_only_source(source):
    """True for local static-reference material, never for REPL observations."""
    value = str(source or "")
    return value in REFERENCE_ONLY_SOURCE_EXACT or any(
        value.startswith(prefix) for prefix in REFERENCE_ONLY_SOURCE_PREFIXES
    )


# Eight depth levels are canonical. Legacy source buckets remain readable.
LEVELS = {
    "lvl1_architecture", "lvl2_components", "lvl3_packages", "lvl4_modules",
    "lvl5_types", "lvl6_members", "lvl7_objects", "lvl8_implementation",
    "lvl1_executable", "lvl2_native_engine", "lvl3_python_runtime",
    "lvl4_python_client", "lvl5_data_resources",
}
CANONICAL_LEVELS = (
    "lvl1_architecture", "lvl2_components", "lvl3_packages", "lvl4_modules",
    "lvl5_types", "lvl6_members", "lvl7_objects", "lvl8_implementation",
)
_PATTERN = re.compile(r"^evidence_(\d{6,})\.jsonl$")
HARD_FILE_LIMIT = 99_000_000
DEFAULT_SHARD_BYTES = 90_000_000
DEFAULT_MAX_SHARDS_PER_LEVEL = None
MANIFEST_VERSION = 1
_COLUMNS = {"id", "level", "created_utc", "source", "content_hash",
            "file_path", "byte_offset", "byte_length"}


class EvidenceStore:
    """The JSONL file owns payload bytes; SQLite stores only metadata and locators."""
    def __init__(self, root, max_file_bytes=HARD_FILE_LIMIT,
                 shard_bytes=DEFAULT_SHARD_BYTES,
                 max_shards_per_level=DEFAULT_MAX_SHARDS_PER_LEVEL):
        self.root = Path(root).resolve()
        self.max_file_bytes = min(int(max_file_bytes), HARD_FILE_LIMIT)
        self.shard_bytes = min(int(shard_bytes), self.max_file_bytes)
        # Segment count is unbounded; each individual segment remains bounded.
        self.max_shards_per_level = None
        if self.max_file_bytes <= 0 or self.shard_bytes <= 0:
            raise ValueError("Evidence storage limits must be positive")
        self._lock = threading.RLock()
        self._pending_manifest_writes = 0
        self.root.mkdir(parents=True, exist_ok=True)
        self.index_root = self.root / "_index"
        self.index_root.mkdir(exist_ok=True)
        self.manifest_path = self.index_root / "storage_manifest.json"
        self.manifest = self._load_manifest()
        self.db = sqlite3.connect(str(self.index_root / "knowledge.sqlite3"),
                                  check_same_thread=False, timeout=30)
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA synchronous=FULL")
        self.db.execute("PRAGMA busy_timeout=30000")
        self._prepare_index()
        for level in LEVELS:
            (self.root / level).mkdir(exist_ok=True)
        self._active_shards = {}
        self._discover_active_shards()
        self._recover_index()

    def _prepare_index(self):
        info = self.db.execute("PRAGMA table_info(evidence)").fetchall()
        if info and not _COLUMNS.issubset({row[1] for row in info}):
            self.db.execute("DROP TABLE evidence")
            self.db.commit()
        self.db.execute("CREATE TABLE IF NOT EXISTS evidence("
                        "id TEXT PRIMARY KEY,level TEXT NOT NULL,created_utc TEXT NOT NULL,"
                        "source TEXT NOT NULL,content_hash TEXT NOT NULL,file_path TEXT NOT NULL,"
                        "byte_offset INTEGER NOT NULL,byte_length INTEGER NOT NULL)")
        self.db.execute("CREATE INDEX IF NOT EXISTS idx_evidence_level ON evidence(level)")
        self.db.execute("CREATE INDEX IF NOT EXISTS idx_evidence_created ON evidence(created_utc)")
        self.db.execute("CREATE INDEX IF NOT EXISTS idx_evidence_hash ON evidence(content_hash)")
        self.db.commit()

    def _load_manifest(self):
        try:
            data = json.loads(self.manifest_path.read_text(encoding="utf-8"))
            if data.get("version") == MANIFEST_VERSION and isinstance(data.get("shards"), dict):
                return data
        except (OSError, ValueError, TypeError):
            pass
        return {"version": MANIFEST_VERSION, "shards": {}}

    @staticmethod
    def _now():
        return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")

    def _discover_active_shards(self):
        # Keep only the highest-numbered path per level; do not retain a
        # directory-sized list of shard paths in memory.
        for level in LEVELS:
            best_number, best_path = 0, None
            for path in (self.root / level).glob("evidence_*.jsonl"):
                match = _PATTERN.match(path.name)
                if match:
                    number = int(match.group(1))
                    if number > best_number:
                        best_number, best_path = number, path
            if best_path is not None:
                self._active_shards[level] = best_path

    def _write_manifest(self):
        temp = self.manifest_path.with_suffix(".json.tmp")
        payload = json.dumps(self.manifest, ensure_ascii=True, sort_keys=True,
                             separators=(",", ":")) + "\n"
        with temp.open("w", encoding="utf-8", newline="\n") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(str(temp), str(self.manifest_path))
        self._pending_manifest_writes = 0

    def _index_record(self, item, path, offset, length):
        eid, level = item.get("id"), item.get("level")
        if not isinstance(eid, str) or level not in LEVELS:
            return
        source, response = str(item.get("source", "")), str(item.get("response", ""))
        digest = item.get("content_hash") or hashlib.sha256(
            (level + "\0" + source + "\0" + response).encode("utf-8")).hexdigest()
        relative = str(path.relative_to(self.root)).replace("\\", "/")
        self.db.execute("INSERT OR IGNORE INTO evidence VALUES(?,?,?,?,?,?,?,?)",
                        (eid, level, item.get("created_utc", ""), source, digest,
                         relative, offset, length))

    def _recover_index(self):
        count = self.db.execute("SELECT COUNT(*) FROM evidence").fetchone()[0]
        files = sorted(p for level in LEVELS for p in (self.root / level).glob("evidence_*.jsonl")
                       if _PATTERN.match(p.name))
        if not count and any(p.stat().st_size for p in files):
            self.manifest["shards"] = {}
            for path in files:
                offset = 0
                with path.open("rb") as stream:
                    for raw in stream:
                        if not raw.endswith(b"\n"):
                            break
                        try:
                            item = json.loads(raw.decode("utf-8"))
                        except (UnicodeDecodeError, ValueError):
                            offset += len(raw)
                            continue
                        if isinstance(item, dict):
                            self._index_record(item, path, offset, len(raw))
                        offset += len(raw)
                self.manifest["shards"][str(path.relative_to(self.root)).replace("\\", "/")] = offset
            self.db.commit()
            self._write_manifest()
            return
        changed = False
        for path in files:
            key = str(path.relative_to(self.root)).replace("\\", "/")
            size = path.stat().st_size
            try:
                offset = int(self.manifest["shards"].get(key, 0))
            except (TypeError, ValueError):
                offset = 0
            if offset < 0 or offset > size:
                offset = 0
            if offset == size:
                continue
            with path.open("r+b") as stream:
                stream.seek(offset)
                tail = stream.read()
                end = tail.rfind(b"\n")
                if end < 0:
                    stream.truncate(offset)
                    tail, new_offset = b"", offset
                else:
                    tail = tail[:end + 1]
                    new_offset = offset + len(tail)
                    if new_offset < size:
                        stream.truncate(new_offset)
            cursor = offset
            for raw in tail.splitlines(keepends=True):
                try:
                    item = json.loads(raw.decode("utf-8"))
                except (UnicodeDecodeError, ValueError):
                    cursor += len(raw)
                    continue
                if isinstance(item, dict):
                    self._index_record(item, path, cursor, len(raw))
                cursor += len(raw)
            self.manifest["shards"][key] = new_offset
            changed = True
        self.db.commit()
        if changed or not self.manifest_path.exists():
            self._write_manifest()

    def _read_row(self, row):
        item_id, level, created, source, digest, relative, offset, length = row
        path = self.root / relative
        with path.open("rb") as stream:
            stream.seek(offset)
            item = json.loads(stream.read(length).decode("utf-8"))
        item["file_path"] = str(path)
        item["content_hash"] = digest
        return item

    def _next_shard(self, level):
        active = self._active_shards.get(level)
        folder = self.root / level
        existing_count, highest_number = 0, 0
        for candidate in folder.glob("evidence_*.jsonl"):
            match = _PATTERN.match(candidate.name)
            if match:
                existing_count += 1
                highest_number = max(highest_number, int(match.group(1)))
        # Reuse the current segment before enforcing the creation limit. Older
        # databases may already contain more segments than today's configured
        # limit; that must not prevent appending to a segment that still has room.
        if active is not None and active.exists() and active.stat().st_size < self.shard_bytes:
            return active
        if self.max_shards_per_level is not None and len(existing) >= self.max_shards_per_level:
            raise RuntimeError("Knowledge capacity reached for %s: %d existing segments; "
                               "configured maximum is %d x %d bytes. "
                               "Export or explicitly curate/archive old evidence; no evidence was deleted."
                               % (level, len(existing), self.max_shards_per_level, self.shard_bytes))
        path = folder / ("evidence_%06d.jsonl" % (highest_number + 1))
        self._active_shards[level] = path
        return path

    def add(self, evidence_id, level, source, response):
        if level not in LEVELS:
            raise ValueError("Invalid evidence level")
        source, response = str(source), str(response)
        if is_reference_only_source(source):
            raise ValueError("Static reference material is not REPL evidence and cannot be stored in wotdata")
        digest = hashlib.sha256((level + "\0" + source + "\0" + response).encode("utf-8")).hexdigest()
        record = {"id": str(evidence_id), "level": level, "created_utc": self._now(),
                  "source": source, "response": response, "content_hash": digest}
        payload = (json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
        if len(payload) > self.shard_bytes:
            raise ValueError("Evidence record exceeds the %d-byte segment target" % self.shard_bytes)
        with self._lock:
            cols = "id,level,created_utc,source,content_hash,file_path,byte_offset,byte_length"
            row = self.db.execute("SELECT " + cols + " FROM evidence WHERE id=?",
                                  (record["id"],)).fetchone()
            if row:
                return self._read_row(row)
            shard = self._next_shard(level)
            if shard.exists() and shard.stat().st_size + len(payload) > self.shard_bytes:
                self._active_shards[level] = None
                shard = self._next_shard(level)
            old_size = shard.stat().st_size if shard.exists() else 0
            try:
                with shard.open("ab") as stream:
                    stream.write(payload)
                    stream.flush()
                    os.fsync(stream.fileno())
                relative = str(shard.relative_to(self.root)).replace("\\", "/")
                self.db.execute("BEGIN IMMEDIATE")
                self.db.execute("INSERT INTO evidence VALUES(?,?,?,?,?,?,?,?)",
                                (record["id"], level, record["created_utc"], source,
                                 digest, relative, old_size, len(payload)))
                self.db.commit()
            except Exception:
                self.db.rollback()
                if shard.exists():
                    with shard.open("r+b") as stream:
                        stream.truncate(old_size)
                        stream.flush()
                        os.fsync(stream.fileno())
                raise
            key = str(shard.relative_to(self.root)).replace("\\", "/")
            self.manifest["shards"][key] = old_size + len(payload)
            self._pending_manifest_writes += 1
            if self._pending_manifest_writes >= 16:
                self._write_manifest()
            record["file_path"] = str(shard)
            return record

    def recent(self, limit=100, level=None):
        cols = "id,level,created_utc,source,content_hash,file_path,byte_offset,byte_length"
        sql, args = "SELECT " + cols + " FROM evidence", []
        clauses = ["source<>? AND source NOT LIKE ? AND source NOT LIKE ?"]
        args.extend(("static-client-reference-catalog", "catalog-context:%", "python-source-module:%"))
        if level:
            if level not in LEVELS:
                raise ValueError("Invalid evidence level")
            clauses.append("level=?")
            args.append(level)
        sql += " WHERE " + " AND ".join(clauses)
        sql += " ORDER BY created_utc DESC,id DESC LIMIT ?"
        args.append(max(1, min(int(limit), 1000)))
        with self._lock:
            return [self._read_row(row) for row in self.db.execute(sql, args).fetchall()]

    def page_after(self, cursor=0, limit=25):
        """Read the next insertion-ordered evidence page using SQLite rowid as a cursor."""
        cursor = max(0, int(cursor))
        limit = max(1, min(int(limit), 100))
        cols = "id,level,created_utc,source,content_hash,file_path,byte_offset,byte_length"
        with self._lock:
            rows = self.db.execute(
                "SELECT rowid," + cols + " FROM evidence WHERE rowid>? "
                "AND source<>? AND source NOT LIKE ? AND source NOT LIKE ? "
                "ORDER BY rowid LIMIT ?",
                (cursor, "static-client-reference-catalog", "catalog-context:%",
                 "python-source-module:%", limit)
            ).fetchall()
            if not rows:
                return [], cursor
            next_cursor = int(rows[-1][0])
            return [self._read_row(row[1:]) for row in rows], next_cursor

    def get(self, evidence_id):
        """Load exactly one evidence payload by ID; never scan JSONL files."""
        cols = "id,level,created_utc,source,content_hash,file_path,byte_offset,byte_length"
        with self._lock:
            row = self.db.execute("SELECT " + cols + " FROM evidence WHERE id=?",
                                  (str(evidence_id),)).fetchone()
            if not row or is_reference_only_source(row[3]):
                return None
            return self._read_row(row)

    def page_level(self, level, cursor=0, limit=50):
        """Read one bounded page from one level using the SQLite rowid cursor."""
        if level not in LEVELS:
            raise ValueError("Invalid evidence level")
        cursor = max(0, int(cursor))
        limit = max(1, min(int(limit), 100))
        cols = "id,level,created_utc,source,content_hash,file_path,byte_offset,byte_length"
        with self._lock:
            rows = self.db.execute(
                "SELECT rowid," + cols + " FROM evidence WHERE level=? AND rowid>? "
                "AND source<>? AND source NOT LIKE ? AND source NOT LIKE ? "
                "ORDER BY rowid LIMIT ?",
                (level, cursor, "static-client-reference-catalog",
                 "catalog-context:%", "python-source-module:%", limit)
            ).fetchall()
            if not rows:
                return [], cursor
            return [self._read_row(row[1:]) for row in rows], int(rows[-1][0])

    def level_summary(self):
        """Return counts from SQLite without reading evidence payloads."""
        result = {}
        with self._lock:
            for level in sorted(LEVELS):
                row = self.db.execute(
                    "SELECT COUNT(*), MIN(rowid), MAX(rowid) FROM evidence "
                    "WHERE level=? AND source<>? AND source NOT LIKE ? AND source NOT LIKE ?",
                    (level, "static-client-reference-catalog",
                     "catalog-context:%", "python-source-module:%")
                ).fetchone()
                result[level] = {"records": int(row[0]), "first_cursor": row[1],
                                 "last_cursor": row[2]}
        return result

    def find_content(self, content_hash):
        cols = "id,level,created_utc,source,content_hash,file_path,byte_offset,byte_length"
        with self._lock:
            row = self.db.execute("SELECT " + cols + " FROM evidence WHERE content_hash=? "
                                  "AND source<>? AND source NOT LIKE ? AND source NOT LIKE ? "
                                  "ORDER BY created_utc,id LIMIT 1",
                                  (content_hash, "static-client-reference-catalog",
                                   "catalog-context:%", "python-source-module:%")).fetchone()
            return self._read_row(row) if row else None

    def stats(self):
        result = {"records": 0, "unique_contents": 0, "total_bytes": 0, "levels": {}}
        with self._lock:
            excluded = ("static-client-reference-catalog", "catalog-context:%",
                        "python-source-module:%")
            result["stored_records_total"] = self.db.execute(
                "SELECT COUNT(*) FROM evidence").fetchone()[0]
            result["reference_only_records"] = self.db.execute(
                "SELECT COUNT(*) FROM evidence WHERE source=? OR source LIKE ? OR source LIKE ?",
                excluded).fetchone()[0]
            result["records"] = result["stored_records_total"] - result["reference_only_records"]
            result["unique_contents"] = self.db.execute(
                "SELECT COUNT(DISTINCT content_hash) FROM evidence "
                "WHERE source<>? AND source NOT LIKE ? AND source NOT LIKE ?",
                excluded).fetchone()[0]
            for level in sorted(LEVELS):
                file_count, size = 0, 0
                for path in (self.root / level).glob("evidence_*.jsonl"):
                    if _PATTERN.match(path.name):
                        file_count += 1
                        try:
                            size += path.stat().st_size
                        except OSError:
                            pass
                result["levels"][level] = {"files": file_count, "bytes": size}
                result["total_bytes"] += size
        return result

    def close(self):
        with self._lock:
            if self._pending_manifest_writes:
                self._write_manifest()
            self.db.close()
