"""Read-only, streaming integrity report for a WoT knowledge store."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

LEVELS = ("lvl1_executable", "lvl2_native_engine", "lvl3_python_runtime",
          "lvl4_python_client", "lvl5_data_resources")
MAX_FILE_BYTES = 99_000_000


def inspect(root):
    root = Path(root).resolve()
    if not root.is_dir():
        raise FileNotFoundError("Knowledge root not found: %s" % root)
    report = {"root": str(root), "total_records": 0, "total_bytes": 0,
              "integrity_errors": [], "levels": []}
    for level in LEVELS:
        folder = root / level
        entry = {"level": level, "segments": 0, "records": 0, "bytes": 0,
                 "oversized_segments": [], "sha256": []}
        if folder.exists():
            for path in sorted(folder.glob("evidence_*.jsonl")):
                entry["segments"] += 1
                size = path.stat().st_size
                entry["bytes"] += size
                report["total_bytes"] += size
                if size > MAX_FILE_BYTES:
                    entry["oversized_segments"].append(path.name)
                digest = hashlib.sha256()
                with path.open("rb") as stream:
                    for line_no, raw in enumerate(stream, 1):
                        digest.update(raw)
                        if not raw.endswith(b"\n"):
                            report["integrity_errors"].append(
                                "%s:%d incomplete final line" % (path.relative_to(root), line_no))
                            continue
                        try:
                            row = json.loads(raw.decode("utf-8"))
                            if not isinstance(row, dict) or not isinstance(row.get("id"), str):
                                raise ValueError("record must be an object with string id")
                            if row.get("level") != level:
                                raise ValueError("record level does not match its folder")
                            expected = hashlib.sha256(
                                (str(row.get("level", "")) + "\0" +
                                 str(row.get("source", "")) + "\0" +
                                 str(row.get("response", ""))).encode("utf-8")).hexdigest()
                            if row.get("content_hash") and row["content_hash"] != expected:
                                raise ValueError("content hash mismatch")
                            entry["records"] += 1
                        except (UnicodeDecodeError, ValueError, TypeError) as exc:
                            report["integrity_errors"].append(
                                "%s:%d %s" % (path.relative_to(root), line_no, exc))
                entry["sha256"].append({"file": path.name, "bytes": size,
                                        "sha256": digest.hexdigest()})
        report["total_records"] += entry["records"]
        report["levels"].append(entry)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default="wotdata")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    result = inspect(args.root)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    print("Knowledge root: %s" % result["root"])
    print("Records: %d | evidence bytes: %d" %
          (result["total_records"], result["total_bytes"]))
    for item in result["levels"]:
        print("%s: %d records | %d segments | %d bytes" %
              (item["level"], item["records"], item["segments"], item["bytes"]))
        for name in item["oversized_segments"]:
            print("  WARNING: %s exceeds hard file limit" % name)
    print("Integrity errors: %d" % len(result["integrity_errors"]))
    for error in result["integrity_errors"][:100]:
        print("  " + error)
    if len(result["integrity_errors"]) > 100:
        print("  ... %d more" % (len(result["integrity_errors"]) - 100))


if __name__ == "__main__":
    main()
