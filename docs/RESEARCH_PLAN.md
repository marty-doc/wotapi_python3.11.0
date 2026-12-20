# WoT client architecture research plan

## Current phase: runtime and capability discovery

Goal: map how the already-running client is implemented and what interfaces it exposes. Do not collect leaf resource contents or recursively crawl the game's VFS.

### 1. REPL contract

- Verify HELLO/COMMAND/RESULT/ERROR/END framing.
- Verify stdout capture with a unique marker.
- Verify one-line Python 2.7-compatible batch execution and the explicit JSON response marker.
- Keep one request in flight. Any timeout, missing END, sequence mismatch or malformed output invalidates the current session.

### 2. Runtime baseline

Record interpreter version/build, platform, encoding, import configuration, built-in names, already-loaded module names and availability of diagnostic modules. Do not import arbitrary client modules to make them appear in the inventory.

### 3. Module surfaces

Prioritize native engine modules and runtime services before broad client packages. For each actual module object, inspect its namespace dictionary without calling exported functions or reading arbitrary descriptors. Record symbol name, runtime type, owning module and available static metadata.

### 4. Native engine API

Separate native extension modules, built-in functions, extension types and Python wrapper classes. Documented BigWorld interfaces are candidates for checking, not proof of current availability. Avoid invoking constructors, mutators, callbacks, timers, network methods, resource loaders or game-state accessors during discovery.

### 5. Client architecture

Map Python package boundaries and relationships such as imports, exposes, inherits and uses-api. Keep source-derived relationships separate from runtime observations. Inspect entity and event systems as static code/API structure before considering any live-object access.

### 6. Knowledge model

Store compact object cards and relationship edges with exact evidence provenance. Use distinct confidence labels:
- confirmed: directly observed in the current client;
- documented-only: present in a reference document but not yet verified live;
- inferred: plausible relationship supported by indirect evidence;
- unavailable: probe attempted but symbol was not available;
- contradicted: evidence conflicts.

### 7. Later work, only after the current phase is stable

- bounded static inspection of selected Python client modules;
- structured native symbol/type cards;
- event/callback taxonomy without registering callbacks;
- dependency graph and searchable object catalog;
- embeddings and RAG over compact, provenance-preserving records.

## Safety boundary

Read-only discovery is the default. Any experiment that calls a live game accessor, registers an event, schedules a callback, mutates a setting, loads a resource or changes a game object requires a separate reviewed experiment with explicit user approval and a cleanup strategy.
