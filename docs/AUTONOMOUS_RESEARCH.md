# Autonomous research pipeline

After the five reviewed read-only REPL probes and bounded module inventory, the knowledge engine uses both local Ollama models.

- Qwen2.5-Coder extracts evidence-grounded facts, subsystem labels, hypotheses, unknowns and next research questions using a JSON schema.
- BGE-M3 embeds evidence in batches. Vectors are cached by model name and content hash in a local SQLite semantic index; query-time cosine similarity retrieves relevant evidence.
- Python validates the structured response, retains evidence IDs and writes compact JSONL and Markdown artifacts.

Files:
- wotdata/ai_knowledge/facts/manifest.json and its active bounded JSONL generation
- wotdata/ai_knowledge/research_report.md
- wotdata/_index/semantic.sqlite3

Model output is untrusted data. Suggested questions are recorded, not executed. The REPL command registry remains locally authored. No model-generated code, imports of discovered client modules, callable invocation, property getter/setter invocation, client state changes or VFS traversal are enabled. Fixed probes may read class dictionaries, MRO, callable documentation and descriptor metadata without executing accessors.

This is the first autonomous knowledge-processing layer, not a claim that native C++ internals or every client API have been discovered.

## Static source intelligence from scripts.zip

Build the optional catalog with:

```powershell
New-Item -ItemType Directory -Force reference, data | Out-Null
Copy-Item <path-to-scripts.zip> reference\scripts.zip
py -3.11 tools\build_client_reference.py reference\scripts.zip data\client_reference.json.gz
```

The builder indexes source paths, module names, import edges, top-level classes and methods, class bases, function argument lists, hashes and reverse-import counts. It reads directly from ZIP entries and never extracts, imports or executes the decompiled code. The generated gzip JSON catalog is loaded by `ClientReferenceCatalog`.

During FULL SCAN, static metadata ranks only module names already observed in the live `sys.modules` inventory. Qwen receives bounded static context and may choose only names from that observed allowlist. Its planner is called once per FULL SCAN to seed the first batch; the remaining batches follow the deterministic ranked queue, avoiding a model round-trip for every eight modules. Planner latency is logged. Per-batch static context is persisted as evidence so later analysis can cite it alongside the REPL response. In addition, FULL SCAN sends the entire compact static module catalog to BGE-M3 in small grouped documents; embedding IDs are cached by model and content hash, so unchanged catalogs are not re-embedded on later runs. Static facts remain explicitly distinct from runtime-confirmed facts.


## Dependency-aware discovery and runtime boundary

The external application now checks that it is running under 64-bit Python 3.11 before opening the GUI. The game process remains the legacy Python 2.7 runtime and is accessed only through the configured REPL socket.

The static source catalog is used to rank modules already returned by the live `sys.modules` inventory. Import edges, reverse-import centrality, and symbol counts improve ordering, but cannot add a module to the inspection allowlist. The REPL scanner remains serialized and read-only; it does not import modules from the archive or invoke discovered callables. The lvl5 probe is metadata-only: it checks whether ResMgr is loaded and explicitly does not traverse VFS or enumerate resource files.

The catalog builder also records relative-import edges, module/class/function docstrings, and qualified class method names. These fields are static source hints, not runtime verification.

## Resumable discovery and knowledge quality

The live module inventory is fingerprinted and the remaining inspection queue is checkpointed in `wotdata/_index/full_scan_state.json`. Each pass inspects at most 200 modules to keep the legacy client REPL responsive. Every completed batch is committed atomically to the checkpoint; a later FULL SCAN resumes the same queue when the live inventory fingerprint is unchanged. A changed inventory starts a fresh queue. Evidence records remain content-addressed and duplicate-safe.

Knowledge extraction now validates every model-provided evidence ID against the exact batch supplied to Qwen. Facts without a valid citation are discarded. A fact based only on static catalog evidence cannot be labelled `verified`; it is capped at `supported`. Equivalent subject/predicate/object triples are merged and their evidence IDs accumulated, then the compact facts file is atomically rewritten rather than appended with duplicates.

The 200-module per-pass limit is intentional protection for the Python 2.7 game process. FULL SCAN can be run again to resume remaining modules; it does not imply that every module in the static archive is loaded or runtime-confirmed.

## One-click autonomous continuation

A FULL SCAN click automatically runs up to five bounded discovery passes (200 module inspections per pass by default), resuming from the saved checkpoint between passes. This gives a default budget of up to 1,000 module inspections per click without issuing an unbounded number of REPL requests. Qwen is used once to select the first batch; subsequent batches use the already-ranked deterministic queue to avoid repeated planner latency. The limit is configurable with `research.max_autonomous_passes_per_click` (1–20). If the live inventory is larger, the remaining queue stays checkpointed for the next click. The static catalog and knowledge processing run after the discovery passes.


## Compact and recoverable evidence storage

The evidence store keeps one append-only JSONL stream per level, split into sequential segments rather than one file per observation. The target segment size is 48,000,000 bytes; the configured hard limit is 99,000,000 bytes. A record larger than the hard limit is rejected before writing. Limits are byte-based (UTF-8), not character counts.

JSONL is the durable source of truth. SQLite is a rebuildable query index. `_index/storage_manifest.json` records the last indexed byte offset for each segment. On startup, the store replays only bytes after those offsets, ignores duplicate IDs with `INSERT OR IGNORE`, and truncates an interrupted incomplete final line. If the SQLite database is missing or empty while JSONL data exists, the index is rebuilt from the segments. The manifest is atomically replaced and checkpointed every 16 writes and on clean shutdown; an uncheckpointed tail is recovered on the next launch.

The store caches the active segment per level, avoiding a directory glob on every evidence append. `EvidenceStore.stats()` reports record count, segment counts and byte totals without loading payloads. Existing smaller segments remain readable; new writes use the configured target size.


## Bounded fact generations

Extracted facts are stored under `ai_knowledge/facts/` as numbered JSONL segments. The target segment size and hard per-file limit use the same configured 48,000,000 / 99,000,000 byte limits as evidence storage. Each analysis builds a new generation in a staging directory, flushes the segment files, writes a generation-local manifest with SHA-256, then atomically switches the top-level manifest. Old generations are deleted only after the new generation is published. If the top-level manifest is missing or damaged, the newest fully published generation can be recovered from its generation-local manifest. The previous `ai_knowledge/facts.jsonl` format is imported automatically and removed only after successful publication.


## Hard storage contract and GitHub export

The authoritative storage rules, record semantics, confidence labels, quotas and full-capacity procedure are in [KNOWLEDGE_BASE_ARCHITECTURE.md](KNOWLEDGE_BASE_ARCHITECTURE.md).

The application enforces a 99,000,000-byte hard per-file ceiling, a 48,000,000-byte JSONL target, at most two evidence segments per each of five levels, at most two fact segments per active generation and a 5,000,000-byte Markdown report. This is a finite budget: when it is full, the application stops adding records and preserves all existing evidence. It never creates unlimited shards or silently deletes old data.

Use `tools/export_knowledge.py` to validate and assemble a fixed GitHub-friendly snapshot. It excludes all local indexes and caches, validates JSONL and checksums, and refuses to exceed the quotas. The export is intentionally not an automatic Git commit.


## Live discovery beyond sys.modules

The lvl4 REPL probe inventories import candidates through pkgutil.iter_modules over configured sys.path entries and __path__ values of packages that are already loaded. It also records built-in module names and importer metadata. This is discovery only: it does not import candidates, execute source files, or claim that a candidate is usable in the running client. Candidate records are stored separately from runtime inspection evidence.

Only names actually present in sys.modules enter the structural module-inspection queue. Unloaded candidates remain explicitly unverified; importing every candidate would execute arbitrary initialization code and can alter the game client. The probe is incremental and read-only, but cannot enumerate native internals or resource namespaces that the running client does not expose through these Python discovery interfaces.

A FULL SCAN now allows up to five bounded passes of 200 module inspections per click (up to 1,000 loaded modules), preserving the queue between clicks. When the live inventory changes, checkpoint reconciliation preserves classifications for surviving names and queues only new names; removed names leave the active queue without deleting their evidence.


## Separate builtin and loaded-module inventories

FULL SCAN stores three distinct runtime-derived views. The lvl2_native_engine evidence source sys.builtin_module_names records names registered as builtin modules; this is not blanket proof that every entry is implemented in C++. The lvl3_python_runtime evidence source sys.modules records names actually present in the live interpreter module cache. A third lvl3_python_runtime record, builtin-sys.modules-overlap, records their intersection and builtin-only/loaded-only counts.

The lists are persisted as separate evidence records with explicit source labels and are never merged. The existing read-only lvl3/lvl4 probes are reused: no imports are performed and no module callables are invoked. The structural inspection queue remains limited to names observed in sys.modules. Native implementation and behavior require separate evidence.


## Expanded passive runtime introspection

The reviewed lvl2 probe records bounded module and class metadata for the
already-loaded native-facing allowlist (BigWorld, ResMgr, Math, GUI, Keys and
WorldEditor). In addition, the lvl4 structural pass records class MRO and
bounded member metadata for classes in each inspected loaded module: exported symbol types, callable documentation, direct bases,
MRO, class member types/docs, and property getter/setter presence and accessor
types/docs. It never calls a method or property accessor.

The lvl4 module batch distinguishes Python `types.FunctionType` objects from
native callables and records bounded class member/descriptor metadata without
calling getters or setters. For Python functions it records bounded code-object metadata:
argument names, `co_filename`, `co_firstlineno`, referenced names, local/free/
cell variable names, flags, local count, stack size and bytecode length. These
are metadata observations, not execution or a semantic disassembly.

When a Python function has a source filename, the application resolves it
against `paths.client_source_roots` (default `reference/`). A successful
match stores the file path, SHA-256 and bounded definition text as separate
lvl4 evidence. Absolute game paths and relative paths such as
`scripts/common/bwdeprecations.py` are normalized to the local reference
tree. Ambiguous basename matches are never guessed. Source files are read
only and are not imported, compiled or executed.

These mechanisms complement, rather than replace, the five-level hierarchy.
The native allowlist is deliberately bounded; additional module families and
resource metadata need separately reviewed probes and explicit limits.
