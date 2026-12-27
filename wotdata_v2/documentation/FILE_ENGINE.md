# WOTDATA v2 file engine

## Modules

- `wotdata_v2_storage.py`: bounded JSON/JSONL I/O, numeric shard rotation, atomic JSON replacement, and path containment.
- `wotdata_v2_validator.py`: dependency-free validation for Entity, Evidence, Relation, and ScanRun.
- `wotdata_v2_index.py`: in-memory ID/name/type/evidence indexes and bounded JSON snapshots.
- `wotdata_v2_manager.py`: public manager facade, record persistence, lookup, index recovery, and file validation.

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
- The engine is not yet connected to the existing GUI or REPL scanner.
- The legacy `wotdata/` remains separate and unchanged.
