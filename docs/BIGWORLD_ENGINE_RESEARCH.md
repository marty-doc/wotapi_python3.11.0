# BigWorld engine research notes

## Repositories inspected

- [izeberg/wot-src](https://github.com/izeberg/wot-src) — continuously updated decompiled World of Tanks client source. Its _stubs directory is useful for understanding Python-facing native extension modules; the ResMgr stub documents the Python-facing resource-manager surface.
- [StranikS-Scan/WorldOfTanks-Decompiled](https://github.com/StranikS-Scan/WorldOfTanks-Decompiled) — unpacked/decompiled WoT Python and XML resources. Useful for client-side call sites and lifecycle relationships, but not proof of native implementation.
- [juho-p/wot-debugserver](https://github.com/juho-p/wot-debugserver) — historical WoT debug console / TCP REPL example. Useful as a protocol and live-context reference; its protocol is not assumed to match this project's framed bridge.
- [v2v3v4/BigWorld-Engine-2.0.1](https://github.com/v2v3v4/BigWorld-Engine-2.0.1) — public BigWorld Engine 2.0.1 source snapshot. Useful for understanding C++ subsystems such as Resource Manager, DataSection, Python integration and engine/client boundaries. It is not the exact World of Tanks engine build.
- [Monstrofil/bigworld-2.0](https://github.com/Monstrofil/bigworld-2.0) — another public BigWorld source snapshot useful for cross-checking engine architecture.

## What changed in this project

The lvl2 probe now inspects the already-loaded native-facing Python modules BigWorld, ResMgr, Math, GUI, Keys, and WorldEditor. It records only module metadata, module dictionary symbol names, value type names, callable flags, and class bases/member names. It does not call any discovered API, import missing modules, walk arbitrary object graphs, invoke descriptors, or read/write resources.

The probe emits a WOT_NATIVE_JSON: marker and is a fixed one-line Python 2.7-compatible expression. The outer Python 3.11 application stores the raw response as lvl2 evidence. Missing modules remain explicitly marked as not loaded; the scanner does not fabricate their API surface.

## BigWorld concepts to model separately

- Native extension surface: built-in modules and C++-implemented types exposed to Python.
- Resource Manager / VFS: ResMgr and DataSection-style APIs are resource abstractions, not ordinary filesystem paths. Opening sections may have I/O or cache effects; no automatic traversal is enabled by this probe.
- Python runtime bridge: Python 2.7 module/type objects and extension bindings differ from Python 3.11 in the research application.
- Client Python layer: decompiled scripts show call sites and usage patterns; they do not prove a symbol is exported by the current native binary.
- Build/version provenance: public engine source and old API docs are architectural references only. Every runtime claim must point to an exact REPL evidence record from the user's installed client.

## Safety boundary

Do not turn documentation examples into automatic calls. In particular, do not invoke callbacks, watchers, player/entity methods, resource open/read functions, or arbitrary callable exports as part of discovery. The next safe extension should be a separately reviewed, read-only metadata probe for a small allowlist of ResMgr type names, followed by user-controlled targeted resource inspection only if needed.


## Structured native evidence

The application retains the original `WOT_NATIVE_JSON:` REPL transcript and also
validates the marker payload into one bounded evidence record per allowlisted
native-facing module. Each record preserves the loaded/not-loaded state, module
origin and bounded symbol/type/class metadata. Malformed or absent markers never
become structured facts; the raw transcript remains available for diagnosis.
