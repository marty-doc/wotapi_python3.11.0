# REPL introspection methods and evidence policy

This document describes the passive inspection capabilities used by the
Python 3.11 research application against the running WoT Python 2.7 client.

## Evidence layers

| Evidence state | Meaning |
|---|---|
| Discovered | A name appeared in a runtime inventory or a local source tree. |
| Loaded | A module was present in the live \`sys.modules\` mapping. |
| Introspected | Metadata was read from a live module/type/function dictionary. |
| Documented | A binding exposed a docstring or signature-like text. |
| Source-resolved | A live Python function's \`co_filename\` was matched to a local source file. |
| Observed | A value or event was observed in the running process. |
| Behavior verified | A controlled, explicitly approved experiment confirmed behavior. |

These states are not interchangeable. A builtin-module name does not prove a
C++ implementation; a docstring signature does not prove all call forms; a
decompiled source call site does not prove the current runtime exports it.

## Passive techniques implemented

### Module and runtime inventory

- \`sys.builtin_module_names\`: names registered as builtins.
- \`sys.modules\`: modules already loaded in the embedded interpreter.
- Their intersection is stored separately.
- \`sys.path\`, already-loaded package \`__path__\` values and
  \`pkgutil.iter_modules\`: unloaded import candidates, without importing them.
- Module dictionaries: bounded exported names and value types.

### Native types and callables

- \`type()\`, metaclass name and value kind.
- \`__bases__\`, \`__mro__\` and bounded class \`__dict__\` members.
- Callable \`__doc__\` strings, including signatures when a binding documents
  them.
- Property descriptor type, getter/setter presence, accessor type and accessor
  docs. Accessors are never called.
- Native methods are not treated as Python functions merely because
  \`callable()\` returns true. \`inspect.getargspec()\` and
  \`inspect.getsource()\` are not assumed to work for C++ bindings.

### Python functions and wrappers

For \`types.FunctionType\` the scanner reads \`func_code\` metadata:
\`co_argcount\`, argument names, \`co_filename\`, \`co_firstlineno\`,
\`co_names\`, local/free/cell variable names, flags, local count, stack size
and bytecode length. The loaded-module structural pass also inspects bounded
class member dictionaries and captures Python method source locations.

The application resolves \`co_filename\` against \`reference/\` (configurable
through \`paths.client_source_roots\`). It prefers the relative path, then a
unique indexed path; it never guesses when multiple candidates exist. It
stores the matching definition, file path and SHA-256 as separate evidence.
Source text is read only, not imported, compiled or executed.

### Static source intelligence

The optional \`reference/scripts.zip\` catalog indexes module paths, imports,
reverse-import relationships, class/function names, docstrings and signatures.
It ranks candidates and supplies context to the model, but cannot authorize
runtime imports or calls. The extracted \`reference/\` tree is independently
used to resolve live \`co_filename\` values.

## Deliberately not automatic

- Importing discovered-but-unloaded modules.
- Calling arbitrary native or Python exports.
- Creating game objects or invoking constructors.
- Reading/writing VFS resources or traversing resource namespaces.
- Calling property getters/setters.
- Broad \`gc.get_objects()\` walks or memory/refcount scans.
- Global profiling hooks that alter runtime behavior.
- TypeError-based signature fuzzing or generated REPL code.

These techniques can execute client code, change state, cause I/O, stall the
game or exhaust memory. They require separate, narrowly scoped and reviewed
experiments. The live REPL remains serialized: one request at a time.

## Next safe research extensions

1. A bounded Python 2.7 bytecode decoder for selected already-discovered
   functions, operating on captured code-object bytes rather than executing
   them.
2. Targeted native module families beyond the current allowlist, selected by
   observed runtime evidence.
3. A separately reviewed ResMgr metadata probe before any user-directed
   resource inspection.
4. Evidence graph edges linking module, class, member, source definition,
   imported dependencies and runtime observations.


**Evidence rule:** only REPL-returned payloads may become knowledge evidence. Static source is a scanner hint, never a knowledge source.


## Expanded lvl2, lvl3 and lvl5 metadata

The reviewed level templates now capture more of the live boundary without executing discovered APIs:

- **lvl2:** native-facing module object type, origin, package path, module dictionary size and a capped symbol inventory (1,200 entries per allowlisted module), alongside the existing type/class/MRO/property metadata.
- **lvl3:** runtime version/build identifiers, builtin and loaded module names, import-hook and path-hook type names, importer-cache size, and interpreter flags. Hook functions are not called.
- **lvl5:** already-loaded resource-related modules selected by module-name terms (ResMgr, resource, VFS, archive and DataSection). The probe records bounded symbol/type/doc/class metadata with limits of 32 modules, 300 symbols per module, 100 class members and 1,000 doc characters.

These probes do not import modules, invoke callables or descriptors, traverse VFS namespaces, open resource sections, read archives or modify client state. Their results are runtime metadata evidence only. They do not prove which resource paths exist, nor reveal unexported C++ internals. Static scripts and public BigWorld source remain architectural hints, not runtime evidence.


## Package-path discovery regression guard

A Full Scan transcript exposed a None-only response during lvl4 inventory preparation after a long source-catalog build. The previous probe expanded every loaded package __path__ before applying its path limit, and used a side-effect list comprehension to deduplicate paths. The reviewed template now caps package objects before expansion (512 packages, at most four path entries each), caps the combined path list to 128 before calling pkgutil, and uses a bounded set-based deduplication. The inventory parser reports None-only REPL output as a distinct protocol/discovery failure rather than treating it as an empty module inventory. This guard is separate from lvl2/lvl3/lvl5 evidence and prevents a failed lvl4 inventory from silently being interpreted as a complete scan.


## Checkpoint semantics for unavailable modules

A module inventory entry with `status=not_loaded` is not a REPL transport
failure and is not evidence that the module is permanently unavailable. The
scanner now stores these names separately in the `not_loaded` checkpoint
group. It does not schedule the same names again on every Full Scan click when
the observed inventory fingerprint is unchanged. If the inventory changes,
previously not-loaded names are eligible for another passive inspection.
Actual inspection errors remain in `unavailable` and are retried on the next
run. This keeps progress honest: a scan with not-loaded entries remains
`partial`, while its completed REPL work is not needlessly repeated.


## Descriptor-safe REPL inspection

Some embedded extension modules expose a descriptor rather than a mapping when
their `__dict__` attribute is read. The REPL batch builder now accepts a
module/class dictionary only when the returned object exposes mapping-style
`keys()` and `get()`. A non-mapping descriptor is treated as an empty
introspection surface instead of being indexed, which prevents one unusual
native binding from aborting a whole module batch. This is a defensive
introspection fallback; it does not invoke descriptors or claim that the
module has no native API.
