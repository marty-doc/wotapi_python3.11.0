# WOTDATA v2

Portable file-based WoT knowledge base. This is the new database root and is
kept separate from the legacy `wotdata/` directory until migration and engine
tests are complete.

## Non-negotiable format rules

- Knowledge files: UTF-8 `.md`, `.json`, and `.jsonl` only.
- Maximum individual file size: **99,000,000 bytes** (decimal bytes).
- JSONL contains one complete JSON object per line; a record is never split.
- Unlimited directories and numbered shards.
- No SQLite, binary database, or external database service.
- Primary records are authoritative; indexes are rebuildable derived data.
- One manager/writer process owns all writes.
- Every observation retains source and scanner provenance.
- Static source discovery is not proof of a live runtime object.

## Intended layout

```
wotdata_v2/
  manifest.json
  README.md
  schemas.json
  data/
    lvl1_architecture/
    lvl2_components/
    lvl3_packages/
    lvl4_modules/
    lvl5_types/
    lvl6_members/
    lvl7_objects/
    lvl8_implementation/
  indexes/
  scan_runs/
  documentation/
  exports/
```

Each level lazily receives `entities/`, `evidence/<source_kind>/`, and
`relations/` directories. Each collection is stored in numbered JSONL
shards. Directories are created by the file engine when first needed.

## Record model

- **Entity**: stable identity of a package, module, class, function, object,
  component, or resource.
- **Evidence**: an observation about an Entity, with source, scanner, status,
  time, and payload.
- **Relation**: a typed directed edge between two Entities, supported by
  Evidence IDs.
- **ScanRun**: execution history, counters, status, and checkpoint metadata.

Entity identity does not contain source-specific facts. Repeated observations
create more Evidence, not duplicate Entities.

## Sources and evidence statuses

Source kinds: `live_repl`, `local_static`, `static_reference`.

Evidence statuses: `discovered`, `inspected`, `partial`, `unavailable`,
`failed`. These are observation statuses, not a single universal truth score.

## Eight research levels

1. `lvl1_architecture` — architecture and runtime capabilities.
2. `lvl2_components` — engine and client components.
3. `lvl3_packages` — packages and subpackages.
4. `lvl4_modules` — Python modules.
5. `lvl5_types` — classes, subclasses, and MRO.
6. `lvl6_members` — attributes, methods, and dunder members.
7. `lvl7_objects` — live runtime instances and object relationships.
8. `lvl8_implementation` — functions, code objects, closures, and statements.

Static discovery and runtime observations remain separate. A level is complete
only when its required probes and coverage criteria pass.

## File size and sharding

The writer measures UTF-8 encoded bytes before every write. If a complete
JSONL line does not fit, it creates the next numbered shard. JSON documents
that become too large are split by logical collection with a small parts
manifest. Large free-form text belongs in separate Markdown documents
referenced by Evidence.

## Indexes and recovery

Indexes accelerate lookups but are disposable. They must be reconstructible
from primary JSONL shards. Rewritten JSON, index, and manifest files use
temporary sibling files plus atomic replacement. Damaged input is preserved
for diagnosis; it is never silently truncated.

## Migration policy

Legacy `wotdata/` is read-only during rollout. No automatic copy, rewrite,
rename, or deletion is allowed. Migrated observations must retain original
file/record provenance. Unknown legacy provenance is mapped to
`static_reference` with an explicit migration note, never to `live_repl`.

## Current implementation status

Implemented: the standalone WOTDATA v2 storage, validation, index, and manager
modules; bounded JSONL sharding; rebuildable indexes; file validation; and
portable per-level export/import packages with SHA-256 verification and ID
conflict checks.

The live REPL scanner now sends observations to the single-writer data
manager. Each observation is represented as an Entity plus source-aware
Evidence; each level attempt records start and terminal ScanRun events.
Failed probes are retained as failed Evidence and leave the level PARTIAL
when other observations were collected. PARTIAL and interrupted RUNNING
levels can be retried without advancing the eight-level gate.

The existing GUI knowledge tree now reads bounded pages from WOTDATA v2
without changing its visual layout. The legacy `wotdata/` directory remains
separate and is not used as a scanner write target. No automatic migration is
performed. The original game client, `res/`, and `res.zip` are not modified.
