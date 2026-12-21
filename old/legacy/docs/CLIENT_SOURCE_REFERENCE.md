# Decompiled WoT client reference

Decompiled client source can be supplied either as an extracted local tree under
`reference/` (for example `reference/scripts/common/bwdeprecations.py`) or as the
optional user-provided archive `reference/scripts.zip`. These local sources are
not committed to Git and are never imported or executed. The extracted tree is the primary static module and resource source. The ZIP is
retained as a supplementary source and fallback for modules absent from the tree.
Both sources are read as data only; no client code is imported or executed.

## Local setup

1. Place the archive at `reference/scripts.zip`, or set
   `paths.client_source_archive` in `config.json` to its local path.
2. The application builds `data/client_reference.json.gz` automatically
   before FULL SCAN when the archive is available. To build it manually:

   ```powershell
   py -3.11 tools\build_reference_catalog.py reference\scripts.zip data\client_reference.json.gz --root reference
   ```

`data/client_reference.json.gz` is a disposable derived index, not another
source archive. It records the ZIP's name, size, modification timestamp and
SHA-256. On startup/FULL SCAN the application checks that the index still
matches the configured ZIP and rebuilds it when stale. Legacy indexes without
source identity are treated as stale and regenerated from the ZIP.

The builder reads ZIP entries in place. It recursively indexes every configured reference root. Python modules under
`scripts/client`, `scripts/common` and `scripts/client_common` (including nested
packages) receive full static declaration/import/contract analysis. The extracted
directory wins over the ZIP when both contain the same module; ZIP-only modules
remain available as fallback. Other files are inventoried by path, extension,
size, bounded hash/preview and source container.
It records module paths, import edges, class/function names, docstrings,
qualified class methods, bases, signatures, hashes and reverse-import counts.
Unsafe paths, oversized entries, excessive compression ratios and duplicate
module names are skipped or rejected within explicit resource limits.

The catalog also records direct class-body assignments without executing them.
This includes literal class constants and enum-like members, `__slots__`,
annotation declarations, and declarative field registries such as
`SerializableComponent.fields` or schema `OrderedDict` definitions. For
field registries it retains the field names and original expressions (for
example `String(required=True)` or `Integer(default=1)`) so the research
planner can distinguish field names, field factories and default/validation
configuration. These expressions are evidence, not evaluated values; aliases,
dynamic factories and conditional declarations may require live REPL
confirmation.

The catalog is used only as static guidance: it can rank module names already
observed in the live client's `sys.modules` and provide bounded source context
to Qwen. It cannot authorize imports, calls or generated REPL code. Runtime
claims must be confirmed by the serialized, read-only REPL. If
`reference/scripts.zip` is missing, invalid or cannot be indexed, the
application logs a warning and continues live REPL research without static
source hints.


## Resolving live Python source locations

The live REPL batch captures Python 2.7 function metadata including
`func_code.co_filename`, `co_firstlineno`, argument names and referenced code
names. The Python 3.11 application resolves those paths against the configured
`paths.client_source_roots` (default: `["reference"]`). For example,
`scripts/common/bwdeprecations.py` resolves to
`reference/scripts/common/bwdeprecations.py`.

Resolution prefers the exact relative path, then a unique indexed path or
basename. Ambiguous matches are recorded as ambiguous rather than guessed.
Matched files are read with size limits; only the matching function definition
is attached to the evidence record, along with the absolute local path and
SHA-256. No source is imported, compiled or executed. A recorded path that
does not exist relative to the game's current working directory is not treated
as proof that the source is missing from the local reference tree.


## Static declaration extraction (catalog schema 5)

The catalog now keeps every discovered declaration in each accepted source file;
the former 180-symbol per-module cap is removed. Imports are no longer cut off at
160 entries. Declaration rows retain the complete multi-line header, qualified
name, class bases, decorators, docstring, argument names, positional/variadic
kind, defaults and annotations when present. Module constants retain their
source expression and a literal value/type when it can be safely parsed with
`ast.literal_eval`; expressions are never evaluated.

Additional metadata summarizes:
- reflection APIs referenced by the source (`inspect.signature`,
  `getargspec`, `getmembers`, etc.);
- descriptor protocol methods and property declarations;
- namedtuple factory use;
- struct/binary format strings;
- schema-like classes (models, configs, commands, events, components and types).

This is lexical/static evidence, not runtime proof. The parser tokenizes source
without importing, compiling or executing it. Damaged files fall back to the
legacy declaration matcher and remain identifiable by their original path and
hash. AI prompt context remains intentionally bounded; the durable catalog is
not truncated to the prompt window.

## Common and client_common findings

The current Library archive inspected during this analysis contains 14,440 ZIP
entries: 12,225 Python files under `scripts/client`, 1,901 under
`scripts/common`, and 75 under `scripts/client_common`. The common/client_common
trees expose particularly useful shared contracts:

- `client_common/client_request_lib/requester.py`: `Requester`, accessor
  classes, `RequestDescriptor.__get__`, callback wrapping and the
  `BigworldCallbackMutator` metaclass. This provides concrete descriptor,
  metaclass, callback, and request-signature examples.
- `client_common/components_base/auto_properties.py` and
  `component_descriptor.py`: `__get__`, `__set__`, typed/link descriptors,
  field names and component registration semantics.
- `common/serialization`, `serializable_types`, `dict2model`, and
  `game_params_common`: field definitions, model construction, binary/XML
  serialization and shared data contracts.
- `common/AccountCommands.py`, `arena_commands_data.py`, and
  `chat_commands_consts.py`: command identifiers, request IDs, namedtuple
  payloads and chat marker enumerations.
- `common/visual_script`: metaclass-collected struct fields, enum values,
  slot types and conversion methods.
- `common/Lib/inspect.py`: the bundled Python 2.7 inspect implementation,
  including `getmembers`, `classify_class_attrs`, `getmro`, `getargs` and
  `getargspec`.

The bundled inspect implementation is a reference for Python 2.7 code-object
metadata, not a reason to call every inspect helper blindly. In particular,
`getmembers` resolves attributes with `getattr`, which can execute descriptor
logic. The live scanner should prefer safe direct namespace reads and isolate
descriptor inspection; only explicitly approved, non-invoking metadata probes
should run through REPL.

## Deep client contract index (catalog schema 8; unified reference tree)

Each module now also carries a contract_metadata section, extracted
lexically without importing, compiling or evaluating client code:

- enums: Enum/IntEnum/Flag/IntFlag-like classes, literal member values and
  source locations; flag-like names are distinguished from ordinary enums.
- serialization_fields and model_field_types: field factory calls and
  typed dict2model declarations, retaining argument expressions as text.
- schemas: schema/model/component declarations, bases, fields, _fields,
  __slots__ and other declarative field registries.
- serializer_symbols: serializer/deserializer class and function names.
- command_maps: bounded literal command/ID maps, including reverse lookup
  dictionaries such as PLAYER_CMD_NAMES.
- event_names and event_api_symbols: event-style constants and
  subscription/dispatch API names.
- request_classes and request_methods: requester/accessor/service classes
  and request-like method signatures; no request is invoked.
- descriptors: classes implementing the descriptor protocol and the exact
  methods/signatures found in their class body.
- relation_hints: source-level inheritance, decorator and field-declaration
  edges. These are hints, not proof of runtime binding or call flow.

Literal dictionary extraction is capped per mapping and only uses
ast.literal_eval. Expressions that require execution are not resolved.
The catalog schema version was raised so an older catalog is automatically
rebuilt from the configured archive and all configured reference directories. Planner context
includes the new metadata but remains bounded; the full catalog remains the
durable local reference. Static declarations remain separate from live REPL
observations and cannot authorize imports or game API calls.

## Evidence boundary

This catalog is not a knowledge base. Its schema-8 data is local scanner
metadata only. It can rank modules already reported by the live REPL and guide
which runtime surfaces to inspect next. None of its module names, imports,
signatures, class attributes, Enum values, schemas, event names, command maps,
source snippets or resource metadata may be written into `wotdata` or indexed
by BGE/Qwen. A hint becomes evidence only after an independent REPL response.


## Reference hierarchy and evidence boundaries

`reference/` is organized as a source hierarchy, not as runtime evidence:

1. `reference/scripts/client/` — client-facing systems, gameplay, UI, entities, cameras and controllers.
2. `reference/scripts/common/` — shared data contracts, serialization, constants, command maps and common utilities.
3. `reference/scripts/client_common/` — client-side shared components, descriptors, request/accessor infrastructure and callbacks.
4. Other `reference/` subdirectories — decoded XML/JSON/GUI/visual/configuration and binary resource metadata, retained by path and extension.
5. `reference/scripts.zip` — supplementary archive/fallback; extracted files take precedence for duplicate module names.

The static catalog records source provenance and relationships (imports, inheritance,
descriptors, schemas, serializers, events, request-like methods and command maps).
These are candidate relationships only. The five `wotdata/lvl*` folders remain
reserved for serialized live REPL observations; a static hint becomes a runtime
fact only after independent REPL confirmation. The catalog builder has bounded
file/byte limits, does not follow symlinks, and writes its gzip output atomically.
