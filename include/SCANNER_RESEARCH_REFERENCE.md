# WoT scanner research reference

This document records implementation-relevant findings from the two reference repositories.
It is a design reference for the scanner and WOTDATA store, not a runtime dependency.

## Sources examined

- WoT scripts: marty-doc/wotapi_python3.11.0, old/reference/scripts
  - client: 12,224 tree entries
  - client_common: 89 tree entries
  - common: 2,123 tree entries
- BigWorld engine: marty-doc/BigWorld, branch main
  - BigWorld 2.0.1 source, especially src/client, src/common,
    src/lib/pyscript, and src/lib/resmgr.

## 1. Import discovery must understand BigWorld resources

Relevant implementation:
- src/lib/pyscript/res_mgr_import.cpp
- src/lib/pyscript/res_mgr_import.hpp
- src/lib/pyscript/res_mgr_script.cpp
- src/lib/pyscript/py_import_paths.cpp
- src/lib/resmgr/bwresource.cpp
- WoT common/BWUtil.py, especially extendPath().

BigWorld's PyResMgrImportHook / PyResMgrImportLoader implement the Python 2 PEP 302
find_module / load_module protocol. The loader reads .py, .pyc and .pyo resources
through ResMgr; it deliberately declines C extensions (.pyd, .so) because the resource
loader cannot load those from a memory block. __init__.py or its compiled equivalent
is used to identify a package directory.

WoT's BWUtil.extendPath() combines pkgutil.extend_path() with resource-aware checks:
it examines sys.path, ResMgr.isDir() and the package's __init__.py. A package may
therefore have more than one resource path.

Required scanner sources:
1. sys.modules for modules already loaded.
2. sys.path, sys.meta_path, sys.path_hooks, and sys.path_importer_cache.
3. pkgutil.iter_modules() for ordinary import paths and loaders that support enumeration.
4. ResMgr resource directories for BigWorld's custom importer.
5. Each loaded package's __path__ for extended package locations.

pkgutil.iter_modules() alone is insufficient: the BigWorld resource loader implements
find_module / load_module, not a general directory enumeration API.

The resource tree is backed by BigWorld's multi-filesystem layer. Resource paths may
resolve to loose files or packed/ZIP resource containers. ResMgr.openSection(),
ResMgr.isDir() and ResMgr.isFile() should be preferred over os.walk() for resources
inside the running game.

## 2. Import phase order and safety

The required sequence is:
1. Snapshot and inspect all current sys.modules entries.
2. Discover unloaded import candidates without importing them.
3. Import one candidate at a time.
4. Inspect that module immediately.
5. Record failures and continue with the next candidate.
6. Detect modules loaded transitively by an import so they are not imported twice.
7. Keep loaded, unloaded, imported, failed, skipped, and dependency-loaded states separate.

Imports execute module-level code. They can register events, create global objects,
allocate engine resources, start callbacks, or otherwise change live client state.
The BigWorld resource importer can also write a .pyc file after successfully compiling
a source module. The scanner must therefore record import attempts and outcomes and must
never call resource mutation APIs itself. A failed import can still leave partial entries
in sys.modules; snapshot the module table after every attempt.

The REPL remains strictly sequential. Do not parallelize imports or send overlapping
commands to the client.

## 3. DataSection and PackedSection

Relevant engine implementation:
- src/lib/pyscript/py_data_section.hpp
- src/lib/pyscript/py_data_section.cpp
- src/lib/resmgr/datasection.hpp
- src/lib/resmgr/packed_section.hpp
- src/lib/resmgr/packed_section.cpp
- src/lib/pyscript/res_mgr_script.cpp
- src/lib/resmgr/unit_test/test_packed_section.cpp

PackedSection is a native C++ implementation of DataSection. Python normally sees
the PyDataSection wrapper returned by ResMgr.openSection(), not necessarily a
Python class named PackedSection. Searching sys.modules for a PackedSection symbol
cannot discover all packed resources.

Use the common DataSection interface:
- Child enumeration: len(section), keys(), values(), items(),
  child(index), childName(index), name, has_key().
- Typed values: asString, asWideString, asInt, asInt64, asFloat,
  asBool, asVector2, asVector3, asVector4, asMatrix, asBinary,
  asBlob.
- Named child reads: readString, readWideString, readInt, readInt64,
  readFloat, readVector2, readVector3, readVector4, readMatrix,
  readBool, readBlob, and plural variants.
- Resource entry points: ResMgr.root, ResMgr.openSection, ResMgr.isDir,
  ResMgr.isFile, and ResMgr.resolveToAbsolutePath.

Important details:
- keys() preserves child order and can contain duplicate names.
- items() returns (name, DataSection) pairs in child order.
- readString(name) and similar named readers use the first matching child.
  To preserve duplicate keys, enumerate by child index instead of converting keys
  to a dictionary.
- PackedSection is read-only in the native implementation. The scanner must not call
  write*, createSection, deleteSection, or save.
- Binary payloads must be bounded. Store length, digest and a short preview by default;
  do not dump arbitrarily large blobs into a single REPL response.
- The concrete XML/Binary/Packed implementation may be opaque through the Python wrapper.
  Report the exposed interface and backend certainty honestly.

PackedSection's native file layout includes a magic number, version, null-terminated
string table, child count, child records (data offsets and key indices), and concatenated
data blocks. The high bits of data offsets encode section types:
DATA_SECTION, STRING, INT, FLOAT, BOOL, BLOB, ENCRYPTED_BLOB, ERROR.
The native reader handles typed values and special Matrix34 child rows. Prefer the
runtime DataSection API over manually parsing this binary format.

## 4. WoT Python object model and component relationships

Relevant WoT examples:
- client/Avatar.py
- client_common/components_base/auto_properties.py
- client_common/components_base/component.py
- client_common/components_base/component_controller.py
- client_common/components_base/component_descriptor.py
- client_common/script_component/ScriptComponent.py
- client_common/script_component/DynamicScriptComponent.py
- client/battleground/component_loading.py
- client/battleground/components.py
- common/BWUtil.py
- common/BWAutoImport.py

Findings:
- PlayerAvatar combines BigWorld.Entity with many Python components using multiple
  inheritance. MRO and base-class ownership are important research results.
- ComponentController owns a component collection and drives activate,
  deactivate, destroy, and reset behavior.
- ComponentDescriptor is a descriptor: assignment removes previous components,
  registers or adds new components, records touched descriptors, and stores the value.
- AutoProperty and AutoPropertyInitMetaclass create backing attribute names and
  implement __get__ / __set__.
- DynamicScriptComponent derives from BigWorld.DynamicScriptComponent, links itself
  to a live entity, and reacts to avatar lifecycle events.
- component_loading.py demonstrates asynchronous resource loading, weak callbacks,
  composite loading, and component construction after resource completion.
- BWAutoImport.py monkey-patches standard-library classes and functions. The scanner
  must record monkey-patched members and distinguish original definitions from runtime
  replacements where source/code metadata permits.

The scanner should record explicit graph edges such as:
imports, defines, inherits, owns_component, registers_component,
uses_descriptor, loads_resource, references, creates, and callbacks_to.

## 5. WOTDATA record model

Use stable IDs and explicit relationships rather than storing isolated text dumps.

Recommended record envelope:
- schema_version
- id (module:<qualified_name>, class:<qualified_name>,
  resource:<resource_path>, etc.)
- record_type
- qualified_name
- status (discovered, inspected, imported, failed, skipped, partial)
- source (runtime, module path, resource path, engine source reference)
- data (typed inspection result)
- relations (list of {type, target_id, metadata} edges)

Preserve the distinction between discovered, inspected, imported, inaccessible, skipped,
and failed. A missing result is not proof that an object does not exist.


## 6. WoT component model evidence

The static WoT scripts in `old/reference/scripts` confirm several concrete
relationships that the live scanner should verify only when the corresponding
modules are loaded:

- `components_base/component.py`: the base `Component` lifecycle surface
  consists of `activate`, `deactivate`, and `destroy`.
- `components_base/component_controller.py`: `ComponentController` owns a
  component list, tracks touched descriptors, and exposes activation,
  deactivation, registration, removal, destruction and reset methods.
- `components_base/component_descriptor.py`: `ComponentDescriptor` extends
  `AutoProperty`; assignment removes old components, registers or adds new
  components, tracks the descriptor, and stores the assigned value.
- `components_base/auto_properties.py`: `AutoProperty` implements
  `__get__` / `__set__`; `AutoPropertyInitMetaclass` fills backing field
  names. These are descriptor and metaclass relationships, not ordinary fields.
- `script_component/DynamicScriptComponent.py` and
  `script_component/ScriptComponent.py`: WoT components derive from the
  corresponding BigWorld static/dynamic script component types and connect to
  avatar lifecycle events.
- `client/battleground/component_loading.py`: component creation follows
  resource loading and callback completion; it uses weak references and
  component descriptors.
- `client/Avatar.py`: `PlayerAvatar` uses multiple inheritance with
  `BigWorld.Entity` and numerous gameplay components. Its MRO is therefore
  a high-value level-5 relationship.

These files are static reference evidence, not proof that each class/module is
loaded in a particular live session. The `WOT_COMPONENTS` operation is the
passive runtime counterpart: it inspects loaded module namespaces and class
dictionaries only, and reports missing modules separately.


## 7. Event, callback and asynchronous resource-loading model

The static WoT reference scripts add these concrete patterns:

- `common/Event.py` defines `Event`, `SafeEvent`, `LateEvent`,
  `Handler`, `EventManager`, `SuspendedEvent`, `ContextEvent`,
  `EventsSubscriber` and `EventCallback`. Event subscriptions use
  `+=` / `-=` or explicit context subscribe/unsubscribe methods.
- `client_common/script_component/ScriptComponent.py` and
  `DynamicScriptComponent.py` subscribe to `g_playerEvents.onAvatarReady`
  and later unsubscribe. The dynamic component also uses a weak callback
  wrapper and removes its listener during destruction / leaving the world.
- `client/battleground/component_loading.py` stores weak references to the
  component system, prepares weak callbacks, invokes BigWorld's foreground or
  background resource-list loading API, and assigns constructed components
  after loading completes.
- `client/Avatar.py` exposes lifecycle and streamed-data callbacks and uses
  BigWorld resource loading, scheduled callbacks and cancellation APIs.

This implies a relationship model richer than simple class inheritance:
`subscribes_to`, `unsubscribes_from`, `callbacks_to`,
`loads_resource`, `completes_load_for`, `owns_component` and
`lifecycle_hook`. The scanner must infer these edges only from explicit
static code evidence or observed runtime metadata, and retain the evidence
source and confidence.

The new `WOT_RUNTIME_LINKS` probe is the passive runtime counterpart. It
inspects loaded module/class namespaces and function code metadata. It does
not call events, run callbacks, trigger resource loading, or enumerate live
subscriber instances. Runtime presence and static source evidence remain
separate.
