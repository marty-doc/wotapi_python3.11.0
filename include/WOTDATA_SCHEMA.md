# Unified WOTDATA schema

The application uses one WOTDATA v2 database at the project-root `wotdata/`
directory. The legacy `wotdata` record store and the former `wotdata_v2`
store are retired as active databases. Historical Git commits retain their
previous contents; the new active database starts empty.

## Record types

- **Entity** identifies one logical thing: package, module, class, member,
  function, resource, component, or observation target. Its stable identity
  is based on entity type and qualified name.
- **Evidence** records one source-specific observation about an Entity. It
  contains source, scanner/version, level, status, scan-run provenance,
  observation time, and payload.
- **Relation** records a directed typed edge between two Entities, supported
  by Evidence IDs.
- **ScanRun** records a level attempt, source coverage, counters, status,
  and continuation checkpoints.

Entities are shared when source and runtime observations refer to the same
qualified identity. Evidence remains separate by source; disagreements are
never overwritten or silently resolved.

## Source kinds

- `local_static`: offline analysis of the prepared project `res/` tree.
- `live_repl`: observations from the running WoT Python 2.7 client.
- `static_reference`: historical projects and documentation, used as hints
  until confirmed against the current client.

Static discovery is not proof of a live runtime object. Runtime observations
are scoped to the captured client session and moment.

## Evidence statuses

`discovered`, `inspected`, `partial`, `unavailable`, and `failed` are
valid evidence statuses. A failed observation is retained and must not erase
successful evidence from another source or scan run.

## Storage

Primary records are UTF-8 JSONL shards under the eight semantic level
directories. Individual files must not exceed 99,000,000 bytes. JSONL records
are never split across shards. Indexes are rebuildable derived data; primary
records remain authoritative.

All writes pass through the single WOTDATA manager process. Scanner workers
send observations through IPC and never write storage files directly.
