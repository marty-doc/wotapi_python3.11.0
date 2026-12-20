# WoT common and client_common source findings

This document records a static-only examination of the Library archive
`scripts.zip`. The archive was read in place; no member was extracted, imported,
compiled or executed.

## Archive identity and coverage

- Archive size: 67,477,225 bytes.
- SHA-256: `41b3214fc43cf408d7bc6ff692cee878c2577cd46126d2eb96d1d2a7659cc8b3`.
- ZIP entries: 14,440.
- Python source files: 14,201.
- `scripts/client`: 12,225 Python files.
- `scripts/common`: 1,901 Python files.
- `scripts/client_common`: 75 Python files.

The archive hash differs from `719f582c631b9650a0969f27155c217277676ed90b6510978dad581af6d670fd`
recorded in an earlier local scan log. That means the earlier generated catalog
was built from a different archive version. The configured local catalog must
be rebuilt from the current `reference/scripts.zip`; the existing catalog
identity check should reject a stale index automatically.

A Python 3 AST-only pass could parse 1,568 of the 1,901 common files and 73 of
the 75 client_common files. Among those successfully parsed files it counted
4,469 classes and 17,897 functions in common, plus 189 classes and 1,387
functions in client_common. The remaining common files use Python 2 syntax or
constructs not accepted by Python 3's parser (for example long integer
suffixes and Python 2 exec statements). This is why source indexing must be
token-based and must not treat a Python 3 AST parse failure as an invalid or
empty module.

## High-value shared systems

### Request/accessor and callback framework

`scripts/client_common/client_request_lib/requester.py` defines:

- `RequestDescriptor.__get__`: lazily creates an accessor bound to an instance's
  data source; class-level access returns the descriptor itself.
- `BigworldCallbackMutator.__new__`: wraps callable attributes while the class
  is created.
- `bigworld_callback_wrapper` and `_in_bigworld`: marshal callback execution
  through `BigWorld.callback`.
- `Requester.available_data_sources`: maps staging, fake and gateway data
  sources.
- `Requester` descriptor attributes: named service accessors such as clans,
  ratings, strongholds, friends, gifts, mapbox and replay APIs.
- Accessor methods provide concrete argument names/defaults, callback
  conventions and request operation names.

Scanner implication: record metaclasses, descriptor ownership and binding
behavior, wrapper/decorator chains, callback parameters, and service-to-
accessor relationships. Do not invoke request methods during discovery.

### Descriptor and component framework

`components_base/auto_properties.py` defines `AutoProperty`,
`TypedProperty`, `LinkDescriptor` and `AutoPropertyInitMetaclass`.
`component_descriptor.py` adds `ComponentDescriptor` and
`ComponentDescriptorTyped`, which maintain component registration when
attributes are assigned.

Scanner implication: distinguish data descriptors from non-data descriptors,
record `__get__`, `__set__`, `__delete__`, descriptor class and stored field
name. Never trigger descriptor behavior just to learn its shape; inspect the
raw owner namespace and descriptor type instead.

### Shared data and serialization contracts

Useful packages and modules include:

- `common/serialization/definitions.py`, `field.py`,
  `serializable_component.py`, `component_bin_serializer.py`,
  `component_bin_deserializer.py`, `component_xml_deserializer.py`.
- `common/serializable_types` and its customization-specific modules.
- `common/dict2model/schemas.py`, `types.py`, and extensions.
- `common/game_params_common/schema.py`, `base_manager.py`, and `scope.py`.
- `common/params_schemas`, `config_schemas`, and feature-specific schema
  packages.

Scanner implication: extract field names, declared types, optional/default
values, serializer/deserializer pairs, binary layout/format strings, and
schema inheritance as separate relations. Preserve source line and source
hash; a schema declaration is static evidence until confirmed in the live
runtime.

### Commands, events and identifiers

High-value files include `common/AccountCommands.py`,
`common/arena_commands_data.py`, `common/chat_commands_consts.py`,
`common/entity_events.py`, `common/Event.py`,
`common/events_container.py`, and `common/events_handler.py`.

Scanner implication: capture constant identifiers and literal values, reverse
maps, namedtuple fields, event names, command/request IDs and references from
call sites. Keep identifiers distinct from executable command methods; never
send discovered game commands to the client as part of introspection.

### Visual-script type system

`common/visual_script/type.py` defines `VScriptType`,
`VScriptEnum`, `VScriptStructField`, `AllowVScriptStruct` and
`VScriptStruct`. Its metaclass gathers inherited struct fields from
descriptors. `slot_types.py` defines slot types and array wrappers.

Scanner implication: record metaclass, inherited field maps, descriptor field
types, enum values and type-conversion methods. This is a useful pattern for
discovering structured types beyond ordinary Python annotations.

### Python 2.7 reflection implementation

`common/Lib/inspect.py` is the bundled inspect implementation. It includes
`ismodule`, `isclass`, `ismethod`, `ismethoddescriptor`,
`isdatadescriptor`, `isfunction`, `isbuiltin`, `getmembers`,
`classify_class_attrs`, `getmro`, `getargs`, `getargspec`,
`getargvalues`, `getcallargs`, source helpers and frame/stack helpers.

Important safety distinction: `getmembers` iterates `dir()` and calls
`getattr()`; `classify_class_attrs` also resolves attributes. Those helpers
can activate descriptors. The live scanner should prefer direct
`module.__dict__` and `class.__dict__` access, `func_code` metadata, direct
`__bases__`/`__mro__` and safe descriptor type metadata. Any getter or
callable execution must remain excluded unless separately authorized.

## Recommended research record model

For each static or runtime symbol, retain independent fields rather than a
single rendered signature:

- identity: module, root, qualified name, owner, source path, source line,
  source SHA-256;
- kind: module, class, metaclass, function, method, property, descriptor,
  constant, enum, namedtuple, schema, event, command or unknown;
- call contract: ordered parameter names, parameter kinds, defaults,
  annotations, return annotation, varargs/kwargs, Python code flags;
- type contract: bases, MRO, metaclass, slots, descriptor protocol, enum
  members, namedtuple fields, schema fields;
- data contract: literal constants, struct format, serializer/deserializer,
  XML/JSON/binary field names and value types;
- relations: imports, imported-by, wraps, descriptor owner, callback target,
  event subscription, command identifier, serializer pair;
- provenance: static-source / live-REPL / inferred, observation time,
  inspection method, verification status, warning and failure.

Static and live facts must never overwrite each other. A static source symbol
can prioritize a REPL investigation, but only a live observation can establish
that the symbol is loaded in the current WoT process.


## Follow-up implementation in catalog schema 7

The static contract extractor is now applied to every indexed Python module across `scripts/client`, `scripts/common` and `scripts/client_common`, not only to the shared packages discussed above. It records enum/flag members, serialization field factories, model field types, schema declarations, serializer/deserializer symbols, literal command maps, event identifiers and event API names, request/accessor classes and method signatures, descriptor protocol implementations, and source-level inheritance/decorator/field edges. Literal dictionaries are decoded only with `ast.literal_eval` and capped; all other expressions remain source text. Planner context has separate per-category limits so large maps or enum declarations do not flood the model prompt. Catalog schema 7 invalidates schema-6 indexes automatically.


## How these findings are used

The counts and examples in this document describe the local decompiled
archive, not facts about the running client. They are used to improve
candidate ranking and plan REPL inspections. They are deliberately excluded
from the knowledge base; only runtime responses collected through WoT REPL
can establish evidence.
