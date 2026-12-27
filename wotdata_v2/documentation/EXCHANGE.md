# WOTDATA v2 portable level exchange

## Package contents

A level export is a standalone directory containing:

- `manifest.json`: package format/version, research level, record counts, file sizes, and SHA-256 checksums.
- `records_NNNN.jsonl`: complete Entity, Evidence, Relation, and ScanRun records for exactly one research level.

Derived indexes are intentionally excluded. The receiving database rebuilds or updates its own indexes. All package data files use UTF-8 and remain at or below 99,000,000 bytes. JSONL records are never split between shards.

## Integrity and validation

Before import, the exchange module verifies:

1. Package format, package version, database format version, and schema version.
2. Every listed file exists, uses an allowed extension, stays inside the package directory, and respects the size limit.
3. Every file's exact byte size and SHA-256 digest.
4. Every JSONL record parses, passes the WOTDATA v2 record validator, and belongs to the declared level.
5. Record IDs are unique within the package and manifest record counts match the actual records.
6. No unlisted data files or symbolic links are present.

SHA-256 detects accidental or deliberate changes relative to the package manifest. It does not authenticate who created the package; a trusted transport/signature is a separate concern.

## Import conflict policy

The importer completes package verification and ID conflict preflight before writing any records.

- New IDs are imported.
- An existing ID with byte-equivalent JSON data (same parsed object) is skipped.
- An existing ID with different content rejects the import before any new records are appended.

The primary store is append-only. An I/O failure during the write phase can still leave a partial import; rerunning the same package is safe because identical IDs are skipped. Cross-level references are retained as IDs and are not required to resolve inside a single-level package.

## Python API

```python
from include.wotdata_v2_exchange import WOTDataV2Exchange
from include.wotdata_v2_manager import WOTDataV2Manager

with WOTDataV2Manager("wotdata_v2") as database:
    exchange = WOTDataV2Exchange(database)
    exchange.export_level("lvl4_modules", "exports/lvl4_modules_package")
    report = exchange.verify_package("exports/lvl4_modules_package")
    result = exchange.import_level("incoming/lvl4_modules_package")
```

The export destination must not already exist. Verification is read-only. Import saves the receiving database's indexes after a successful write batch.
