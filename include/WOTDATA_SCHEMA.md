# WOTDATA record schema v1

WOTDATA keeps the existing eight research levels. Schema v1 adds three
source-aware record types without moving or rewriting legacy JSONL records.

## Record types

- **Entity** identifies one logical thing: a package, module, class, method,
  function, resource, component, or an explicitly named observation target.
  Its stable ID is `entity:<entity_type>:<qualified_name>`.
- **Evidence** records one observation about an entity. It contains the source,
  scanner/version, level, status, scan-run ID, observation time, and payload.
  Its ID is a deterministic hash of the observation identity, excluding the
  observation timestamp and mutable status.
- **Relation** records a directed typed edge between two entities. Its stable
  ID depends on source entity, target entity, and relation type. Evidence IDs
  are merged when another source confirms the same edge.

## Source kinds

The initial supported source kinds are:

- `local_static`: offline analysis of files in the project's `res/` workspace;
- `live_repl`: observations obtained from the running WoT client's REPL;
- `static_reference`: reference material, documentation, and legacy projects.

A source must not be treated as stronger than the evidence it actually
contains. In particular, static discovery is not proof of a live runtime
object.

## Storage and compatibility

Typed records are stored in separate JSONL shards inside their existing
research level directories:

- `entities.jsonl`
- `evidence.jsonl`
- `relations.jsonl`

The existing `records.jsonl` shards and eight level names remain supported.
There is no automatic migration, deletion, or rewriting of legacy records.
The public `WOTDataManager` exposes `build_entity`, `build_evidence`,
`build_relation`, `store_entity`, `store_evidence`, and `store_relation`.
The manager worker IPC allowlist exposes the same operations.

All writes must go through the single WOTDATA manager process. Scanner workers
must not write these JSONL files directly. Indexes remain rebuildable derived
data; they are not the source of truth.

## Evidence statuses

`discovered`, `inspected`, `partial`, `unavailable`, and `failed` are
valid evidence statuses. A failed observation is retained as evidence and
must not erase earlier successful evidence from another source or scan run.
