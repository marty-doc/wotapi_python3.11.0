"""Export a fixed-size, GitHub-friendly knowledge snapshot from local wotdata."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import tempfile
from pathlib import Path

LEVELS = (
    "lvl1_executable", "lvl2_native_engine", "lvl3_python_runtime",
    "lvl4_python_client", "lvl5_data_resources",
)
MAX_FILE_BYTES = 99_000_000
TARGET_FILE_BYTES = 90_000_000
MAX_SHARDS_PER_LEVEL = 16
MAX_FACT_SHARDS = 2
MAX_REPORT_BYTES = 5_000_000
EVIDENCE_NAME = re.compile(r"^evidence_\d{6,}\.jsonl$")
FACT_NAME = re.compile(r"^facts_\d{6}\.jsonl$")


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def validate_jsonl(path):
    count = 0
    with path.open("r", encoding="utf-8") as stream:
        for number, line in enumerate(stream, 1):
            if not line.endswith("\n"):
                raise ValueError("%s:%d is not newline terminated" % (path, number))
            try:
                row = json.loads(line)
            except ValueError as exc:
                raise ValueError("%s:%d contains invalid JSON: %s" % (path, number, exc))
            if not isinstance(row, dict):
                raise ValueError("%s:%d must contain a JSON object" % (path, number))
            count += 1
    return count


def export(source_root, output, replace=False):
    source_root = Path(source_root).resolve()
    output = Path(output).resolve()
    if not source_root.is_dir():
        raise FileNotFoundError("Knowledge root not found: %s" % source_root)
    if output.exists() and not replace:
        raise FileExistsError("Output already exists; pass --replace to rebuild it: %s" % output)
    output.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".knowledge_export_", dir=str(output.parent)))
    entries = []
    level_counts = []

    def add_relative(source, relative, kind):
        destination = staging / relative
        size = source.stat().st_size
        if size > MAX_FILE_BYTES or size > TARGET_FILE_BYTES:
            raise ValueError("%s exceeds the 90,000,000-byte export target" % source)
        records = validate_jsonl(source) if source.suffix == ".jsonl" else None
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
        entries.append({"path": relative.as_posix(), "kind": kind, "bytes": size,
                        "records": records, "sha256": sha256(destination)})

    try:
        for level in LEVELS:
            source_dir = source_root / level
            files = sorted(path for path in source_dir.glob("evidence_*.jsonl")
                           if EVIDENCE_NAME.match(path.name)) if source_dir.exists() else []
            if len(files) > MAX_SHARDS_PER_LEVEL:
                raise ValueError("%s has %d evidence segments; policy allows at most %d. "
                                 "Curate locally before export."
                                 % (level, len(files), MAX_SHARDS_PER_LEVEL))
            level_counts.append({"level": level, "segments": len(files)})
            for path in files:
                add_relative(path, Path(level) / path.name, "evidence")

        fact_root = source_root / "ai_knowledge" / "facts"
        fact_manifest_path = fact_root / "manifest.json"
        fact_count = 0
        if fact_manifest_path.is_file():
            fact_manifest = json.loads(fact_manifest_path.read_text(encoding="utf-8"))
            if fact_manifest.get("version") != 1:
                raise ValueError("Unsupported fact manifest version")
            generation = int(fact_manifest.get("generation", 0))
            if generation:
                generation_dir = fact_root / ("generation_%06d" % generation)
                names = fact_manifest.get("files", [])
                if not isinstance(names, list) or len(names) > MAX_FACT_SHARDS:
                    raise ValueError("Fact generation exceeds fixed segment-count policy")
                digest = hashlib.sha256()
                for name in names:
                    if not isinstance(name, str) or not FACT_NAME.match(name):
                        raise ValueError("Unsafe fact segment name in manifest")
                    segment = generation_dir / name
                    with segment.open("rb") as stream:
                        for block in iter(lambda: stream.read(1024 * 1024), b""):
                            digest.update(block)
                    add_relative(segment, Path("facts") / ("generation_%06d" % generation) / name, "fact")
                if fact_manifest.get("sha256") and digest.hexdigest() != fact_manifest["sha256"]:
                    raise ValueError("Fact generation SHA-256 mismatch")
                generation_manifest_path = generation_dir / "manifest.json"
                if generation_manifest_path.is_file():
                    add_relative(generation_manifest_path,
                                 Path("facts") / ("generation_%06d" % generation) / "manifest.json",
                                 "fact_generation_manifest")
                fact_count = int(fact_manifest.get("records", 0))
                add_relative(fact_manifest_path, Path("facts") / "manifest.json", "fact_manifest")
        elif (source_root / "ai_knowledge" / "facts.jsonl").is_file():
            legacy = source_root / "ai_knowledge" / "facts.jsonl"
            add_relative(legacy, Path("facts") / "facts_000001.jsonl", "legacy_facts")
            fact_count = validate_jsonl(legacy)

        report = source_root / "ai_knowledge" / "research_report.md"
        if report.is_file():
            if report.stat().st_size > MAX_REPORT_BYTES:
                raise ValueError("research_report.md exceeds 5,000,000-byte policy")
            add_relative(report, Path("research_report.md"), "report")

        total_bytes = sum(item["bytes"] for item in entries)
        manifest = {
            "schema_version": 1,
            "generated_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "limits": {"hard_file_bytes": MAX_FILE_BYTES, "target_file_bytes": TARGET_FILE_BYTES,
                       "max_evidence_segments_per_level": MAX_SHARDS_PER_LEVEL,
                       "max_fact_segments": MAX_FACT_SHARDS, "max_report_bytes": MAX_REPORT_BYTES},
            "levels": level_counts, "fact_records": fact_count,
            "file_count": len(entries), "total_bytes": total_bytes, "files": entries,
        }
        (staging / "knowledge_manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (staging / "README.md").write_text(
            "# WoT API Browser — knowledge snapshot\n\n"
            "Portable snapshot exported from local wotdata. Contains bounded JSONL evidence/facts, "
            "a Markdown report and manifests. SQLite indexes, logs, REPL checkpoints, embeddings, "
            "caches and source archives are intentionally excluded.\n\n"
            "JSONL files are UTF-8, newline-delimited JSON objects. Each file is at most "
            "48,000,000 bytes (hard ceiling 99,000,000 bytes). There are at most sixteen evidence "
            "segments per research level and two fact segments. See knowledge_manifest.json "
            "for byte counts, record counts and SHA-256 hashes.\n", encoding="utf-8")
        backup = None
        if output.exists():
            backup = output.with_name(output.name + ".previous")
            if backup.exists():
                shutil.rmtree(backup)
            os.replace(str(output), str(backup))
        try:
            os.replace(str(staging), str(output))
        except Exception:
            if backup is not None and backup.exists():
                os.replace(str(backup), str(output))
            raise
        if backup is not None and backup.exists():
            shutil.rmtree(backup)
        return manifest
    except Exception:
        shutil.rmtree(staging, ignore_errors=True)
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default="wotdata", help="Local knowledge root (default: wotdata)")
    parser.add_argument("--output", default="knowledge_base", help="Portable export folder")
    parser.add_argument("--replace", action="store_true", help="Replace an existing export folder")
    args = parser.parse_args()
    manifest = export(args.source, args.output, args.replace)
    print("Knowledge export complete: %d files, %d bytes" %
          (manifest["file_count"], manifest["total_bytes"]))
    print("Output: %s" % Path(args.output).resolve())


if __name__ == "__main__":
    main()
