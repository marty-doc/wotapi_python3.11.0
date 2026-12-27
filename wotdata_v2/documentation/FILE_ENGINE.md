# WOTDATA v2 file engine

## Modules

- `wotdata_v2_storage.py`: bounded JSON/JSONL I/O, numeric shard rotation, atomic JSON replacement, and path containment.
- `wotdata_v2_validator.py`: dependency-free validation for Entity, Evidence, Relation, and ScanRun.
- `wotdata_v2_index.py`: in-memory ID/name/type/evidence indexes and bounded JSON snapshots.
- `wotdata_v2_manager.py`: public manager facade, record persistence, lookup, index recovery, and file validation.
- `wotdata_v2_exchange.py`: portable per-level export/import, SHA-256 verification, schema checks, and ID conflict preflight.

## Minimal use

```python
from include.wotdata_v2_manager import WOTDataV2Manager

with WOTDataV2Manager("wotdata_v2") as database:
    database.store_entity(entity_record)
    database.store_evidence(evidence_record)
    found = database.get_record(entity_record["id"])
```

The context manager checkpoints indexes on clean exit. For long-running batches,
call `save_indexes()` at explicit checkpoints. If the process stops before an
index checkpoint, the next manager startup detects the primary shard size
change and rebuilds the index.

## Important operational constraints

- One manager/writer process per WOTDATA root.
- Worker processes may prepare records but must send them to the writer.
- Records are append-only. Repeating an identical ID and payload is idempotent;
  reusing an ID with different content is rejected. Store a new Evidence record
  for a new observation instead of rewriting old evidence.
- The REPL scanner calls the v2 writer through the data-manager IPC channel;
  scanner workers never open or write the database files.
- The data-manager process owns the WOTDATA v2 writer. The legacy manager
  remains available for compatibility reads but is not initialized or written
  by scanner startup.
- The existing GUI knowledge tree reads v2 record-type counts and bounded
  record pages through the same data-manager process; its visual layout is
  unchanged.
- Scanner progress checkpoints are stored atomically at
  `scan_runs/progress.json` inside v2, not in legacy `research_status.json`.
- Failed probes are stored as Evidence with status `failed`. A level with
  failed probes or persistence errors remains `PARTIAL`; it does not advance
  the sequential research gate. Interrupted `RUNNING` levels restore as
  `PARTIAL` and can be retried.


## Portable exchange

Use `WOTDataV2Exchange` to export one research level to a standalone package,
verify a received package, or import it into another WOTDATA v2 root. Packages
contain primary records only; receiving indexes are rebuilt from those records.
See [EXCHANGE.md](EXCHANGE.md) for the package contract and conflict policy.
