# WoT research hierarchy

This hierarchy groups findings inside the five durable evidence levels. It is a logical taxonomy within the existing level documents and JSONL shards; it does not create a file per module, class or resource.

## Level 1 — executable and process
- Executable identity: path, version, PE architecture, hashes and build metadata.
- Runtime launch context: process arguments, working directory, environment and loaded image inventory when safely observable.
- Native dependency map: DLL names, versions, imports/exports and dependency edges.
- Boundary to the embedded engine/runtime: distinguish directly observable facts from lower-level questions.

## Level 2 — native engine / BigWorld core
- Native modules and Python bindings: module origin, exposed types, callable/property descriptors and signatures.
- Engine subsystems: entity/world, space, physics, camera, rendering, audio, networking, input and resource/VFS services.
- Object model: native type hierarchy, exposed MRO, inheritance, ownership and lifecycle.
- Event/callback surfaces: registration, dispatch, callback wrappers and descriptor behavior.
- Unknown native internals: mark as not exposed through REPL; never infer C++ implementation from a Python name.

## Level 3 — embedded Python runtime
- Interpreter/build identity, ABI, flags, builtins and runtime configuration.
- Module discovery: sys.modules, builtin names, importers, sys.meta_path, path hooks, import caches and search paths.
- Runtime reflection: safe namespace reads, code-object metadata, signatures, docs and descriptor classification.
- Runtime services: GC, memory, threading, exception hooks, codecs and standard-library compatibility.
- Keep builtin availability, loaded state and successful REPL inspection as separate facts.

## Level 4 — Python client
Use the extracted source tree package boundaries as the first grouping dimension:
- client: gameplay/client controllers, Account/Avatar/Vehicle/Arena, cameras, input, GUI and presentation.
- common: shared constants, commands, serialization, schemas, model types, protocol definitions and utilities.
- client_common: shared components, descriptors, request/accessor abstractions, callback adapters and registration helpers.

Within these packages, group findings by subsystem and contract: account/session lifecycle; avatar, vehicle, arena and battle mechanics; GUI, hangar, camera, input and notifications; entities, components, descriptors and state machines; network requests, commands, callbacks and events; serialization, schemas, enums, constants and configuration; service managers and cross-package dependencies.

Static imports, bases, decorators, field registries and request-like method names are candidate edges. The live REPL decides whether a module/type/member is actually loaded, available and callable.

## Level 5 — data and resources
- Resource access surface: already-loaded ResMgr, DataSection and related types.
- Resource families: XML, GUI, visual scripts, JSON/config, localization, maps, models, textures, materials, particles, sounds and archives.
- Resource identity: relative path, extension, size, container, bounded hash/preview and source provenance.
- Relationships: source-to-resource references, schema/config-to-consumer links and resource-to-resource dependencies when exposed by static or REPL observations.
- Start with metadata and already-loaded objects. Do not perform unbounded VFS traversal or bulk resource reads.

## Evidence and provenance model
Every persisted knowledge fact must link to exact REPL evidence IDs. Keep these statuses distinct:
- repl_confirmed — directly supported by a returned REPL observation.
- runtime_observed — observed at runtime, with exact surface and context recorded.
- static_candidate — found only in extracted/decompiled source or resource metadata.
- repl_unavailable — a candidate was queried and REPL reported it unavailable.
- not_loaded — inventory indicates the name is not loaded; this is not proof it does not exist.
- inferred — a relationship inferred from multiple facts, with all supporting evidence IDs listed.

Static catalog data remains outside wotdata evidence and semantic facts. It may prioritize names already discovered by REPL and supply bounded source context; it must never authorize imports or callable invocation. REPL remains the only runtime validation channel, and requests are serialized.

## Current repository baseline (2026-12-20)
The committed scan checkpoint currently reports 9,884 inspected names, 3,168 names in not_loaded, 2 unavailable names, and zero pending names at the checkpoint snapshot. completed=false; inventory is reconciled and not truncated. The storage manifest contains 51 JSONL shards for lvl4_python_client, plus one shard in each of the other four levels. Preserve these observations and checkpoint state; do not reset or re-run the full scan merely to build the static reference catalog. A later inventory fingerprint change may make not_loaded candidates eligible for a controlled retry.
