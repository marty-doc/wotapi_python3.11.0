# External reference sources

These sources are technical references, not authoritative proof of the user's current WoT client build.

## World of Tanks client and REPL

- [izeberg/wot-src](https://github.com/izeberg/wot-src) — decompiled WoT client updated by automation; useful for client Python call sites and native-module stubs.
- [StranikS-Scan/WorldOfTanks-Decompiled](https://github.com/StranikS-Scan/WorldOfTanks-Decompiled) — decompiled Python/XML resources.
- [juho-p/wot-debugserver](https://github.com/juho-p/wot-debugserver) — historical debug console / TCP REPL example.

## BigWorld Engine

- [v2v3v4/BigWorld-Engine-2.0.1](https://github.com/v2v3v4/BigWorld-Engine-2.0.1) — public engine source snapshot.
- [Monstrofil/bigworld-2.0](https://github.com/Monstrofil/bigworld-2.0) — additional public engine source snapshot.
- [Archived BigWorld client Python API](https://howarduong.github.io/github.io/doc/api_python/client_python_api/doc/BigWorld.html) — version-specific documentation only.

## Evidence policy

Label each claim as live-REPL confirmed, decompiled-client observed, engine-source documented, community documented, inferred, unavailable, or contradicted. Preserve the source URL/version and exact evidence ID. Never promote documentation-only or static-source claims to runtime-verified facts.


## Strict evidence boundary

The local `scripts.zip` archive is a scanner hint source only: module ranking,
source-path navigation and selection of follow-up REPL inspections. The
knowledge base is REPL-only. Do not store decompiled source text, static
declarations, archive-derived module lists, source hashes, documentation or
AI-generated guesses as evidence or facts. A static hint becomes knowledge
only after a live REPL response independently confirms it.

## Additional project repositories reviewed

- [marty-doc/wot_api_browser](https://github.com/marty-doc/wot_api_browser) — legacy Python 2.7 implementation. Especially useful: `include/knowledge_taxonomy.py` (domain classification), `include/research_graph.py` (evidence-backed typed edges), `include/vfs_inventory_worker.py` (bounded breadth-first ResMgr path inventory), `include/entity_def_worker.py` (entity contracts), and `include/research_guidance.py` (coverage and provenance policy). These modules are being adapted selectively; the old GUI, Python 2.7 dependencies and resource-copy/decode pipeline are not transplanted wholesale.
- [marty-doc/BigWorld](https://github.com/marty-doc/BigWorld) — engine source snapshot. High-value areas include `BigWorld_2.0.1/src/lib/resmgr/`, generated client C++ API docs for `DataSection`, `PyDataSection` and `PyResMgrImportHook`, and tutorial/auto-test `.def` and `entities.xml` examples.

BigWorld 2.0.1 and older decompiled WoT code are version-specific reference candidates. They can guide safe REPL questions but cannot establish that a symbol, method or behaviour exists in the currently installed WoT client.
