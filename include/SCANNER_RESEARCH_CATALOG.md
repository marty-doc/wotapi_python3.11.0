# Unified WoT scanner research catalogue

The scanner has one eight-level research plan, one collector, and one WOTDATA
root. Each level describes **what** is researched. Source adapters describe
**where** evidence comes from. An analyzer extracts facts; the collector
normalizes and persists them.

- Host process: Python 3.11.
- Game process: WoT Python 2.7.18.
- Main source: serialized live REPL at 127.0.0.1:2222.
- Static source: prepared project `res/` tree (read-only).
- Storage: one WOTDATA v2 database at project-root `wotdata/`.

## Evidence policy

1. A local source declaration is not proof that a module is loaded.
2. A REPL runtime observation is authoritative only for the captured client
   session and moment.
3. Preserve source kind, relative source path, operation, timestamp, status,
   scanner version, and scan-run provenance.
4. Match local and live facts by qualified name and origin. Do not collapse
   conflicting observations. Record matched, local-only, live-only, and
   conflicting states as derived analysis.
5. Keep failed, partial, unavailable, truncated, and skipped results visible.
   A missing observation is not proof of absence.
6. Persist bounded pages as they arrive. Never accumulate the full resource
   tree or all REPL results in client memory.
7. Serialize every REPL request. Keep each command and response bounded.
8. Never mutate game resources. Do not write, save, delete, or alter DataSection
   resources.
9. Never invoke arbitrary game callbacks, event handlers, functions, or
   descriptors merely to inspect them. Do not evaluate properties.
10. Imports execute module top-level code. Import candidates sequentially,
    record each success/failure, and stop after the configured batch limit.

## Sources used together at every level

| Source | What it contributes | What it cannot prove |
|---|---|---|
| `local_static` — project `res/` | File inventory, package/module paths, imports, AST classes, bases, methods, attributes, construction sites, function bodies and XML resource structure | That code is loaded, instantiated, registered, or executed |
| `live_repl` — running WoT | Actual loaded modules, import system, BigWorld/ResMgr namespaces, native exports, runtime classes, members, objects, registrations and code objects | That every client file or every possible runtime state was observed |
| `static_reference` — old projects/docs | Hints, historical behavior, codec/reference knowledge and candidate names | Current-client truth until independently confirmed |

The local scanner ignores `.zip` and `.tmp` files. In particular, it must not
open or modify `res.zip` or zero-byte temporary files. Symlinks are not
followed. The prepared `res/` tree is read-only.

## Eight research levels

| Level | Research target | Local static evidence | Live REPL evidence |
|---|---|---|---|
| 1 — Architecture | Runtime and client architecture | Resource roots, file inventory, extension distribution | Python/runtime capabilities, sys.path, import hooks/cache, loaded modules, engine and resource API |
| 2 — Components | Native engine and WoT components | Resource families, XML roots, DEF/XML inventories | BigWorld/ResMgr namespaces, native interface candidates, component registries, combined module inventory |
| 3 — Packages | Packages and subpackages | `__init__.py`, package paths and hierarchy | Loaded package paths, importer origins and child package enumeration |
| 4 — Modules | Python modules and dependencies | All source modules, pyc companions, imports and origins | Loaded modules, module namespaces, candidate discovery and controlled one-by-one imports |
| 5 — Types | Classes, subclasses and MRO | Class declarations, bases, decorators and method names | Runtime classes, bases, MRO, metaclasses, engine types and component types |
| 6 — Members | Attributes, methods and dunder members | Class methods and class attributes | Runtime member pages, descriptors, signatures, properties (metadata only) and inherited members |
| 7 — Objects | Runtime instances and object links | Static construction sites, explicitly marked as candidates only | Existing module-global instances and bounded object/container summaries |
| 8 — Implementation | Function and code implementation | Function signatures, decorators, docstrings, line spans, statement counts, closures/lambdas and source hashes | Loaded code objects, constants, names, free/cell vars, argument metadata and bounded bytecode |

A static construction site at Level 7 is never labelled a live instance.
Runtime objects are confirmed only by REPL evidence.

## REPL capabilities and controls

The REPL adapter supports:

- bounded paging of `sys.modules`, importer cache, namespaces and engine
  registries;
- inspection of loaded Python and native module exports;
- combined component/global inventory followed by deep class-member and
  container pages;
- package child enumeration through already-loaded packages;
- explicit one-at-a-time module imports, with newly loaded dependencies
  recorded and failures retained;
- descriptor protocol metadata without invoking descriptors;
- function argument/code-object metadata and optional bytecode disassembly;
- read-only ResMgr directory and DataSection inspection with continuation
  offsets, child indices, duplicate names and truncation metadata;
- runtime health counters and bounded snapshots of existing objects.

Unloaded imports are enabled by the research configuration as a controlled
sweep of at most 50 candidates per scan attempt. The scanner inspects already
loaded modules first, then imports candidates sequentially. If candidates
remain, Level 4 stays partial and the Continue action resumes from persisted
module checkpoints. Failed imports remain visible; use the retry-failed option
only when a retry is intended. Native extension candidates are recorded but
are not imported through the Python resource importer.

The scanner does not walk the arbitrary GC heap, retain frame objects, evaluate
properties, invoke callbacks, or call arbitrary functions. These restrictions
protect the game client from state mutation and excessive memory use.

## Persistence model

All sources use the same collector and the same WOTDATA root:

- **Entity** — stable identity of a package, module, class, member, function,
  resource, component or observation target.
- **Evidence** — one source-specific observation, retaining source and status.
- **Relation** — a directed relationship supported by evidence.
- **ScanRun** — level run history, source coverage, counters and checkpoints.

Evidence from different sources attaches to the same logical Entity when
identity matches. Source-specific payloads remain separate. Evidence IDs are
idempotent for unchanged local-static facts; REPL evidence is scoped to its
scan run.

Primary data is stored as UTF-8 JSONL/JSON/Markdown files. Each data file is
limited to 99,000,000 bytes; JSONL records are never split across shards.
Indexes are rebuildable and are not the source of truth. Only the data-manager
process writes WOTDATA.

## Full-scan completion criteria

A level advances only after its required local and REPL phases finish without
unresolved persistence errors. A bounded import batch with candidates remaining
is partial, not complete. Unavailable sources and failed probes are recorded
explicitly. The eight-level progression is sequential; completed levels can
be refreshed without moving the frontier.

The new database starts empty in `wotdata/`. Historical records from the
former legacy `wotdata/` and `wotdata_v2/` stores remain recoverable from Git
history, but are not mixed into the new full-scan results.
