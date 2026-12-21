# Scanner research catalogue

This catalogue describes the live REPL research surface. The host application is
Python 3.11; generated client-side probe source remains compatible with the
WoT Python 2.7 runtime.

## Execution policy

1. Discovery is passive by default. The scanner reads objects already present in
   `sys.modules`, existing namespaces and already-loaded engine APIs.
2. Unloaded modules are candidates only. Import exactly one candidate with the
   explicit `IMPORT_ONE` operation after reviewing its origin.
3. REPL requests are serialized. Never issue concurrent commands to the client.
4. Keep each response bounded. Persist pages and individual results as they are
   received; do not accumulate a complete resource tree in client memory.
5. Never invoke game callbacks, event handlers, properties, descriptors, or
   arbitrary callables merely to inspect them.
6. Resource inspection is read-only. Do not write, create, delete, save, or
   mutate DataSection resources.
7. Mark unavailable, failed, truncated and unverified evidence distinctly.

## Worker operations

| Operation | Purpose | Side effects |
|---|---|---|
| `BASELINE` | Runtime capabilities, import paths, loaded modules, candidate and ResMgr discovery | Passive |
| `CAPTURE_MODULES` | Snapshot current `sys.modules` | Passive |
| `SCAN_MODULES` | Inspect loaded modules and discover candidates | Passive by default |
| `IMPORT_ONE` | Import one reviewed module and record newly loaded dependencies | Controlled import |
| `NATIVE_MODULE` | Inspect members of an already-loaded native/Python module | Passive namespace read |
| `DESCRIPTOR` | Inspect descriptor protocol and property metadata without invoking it | Passive metadata read |
| `FUNCTION_DETAIL` | Inspect function metadata, code object, arguments and optional bytecode | Passive metadata read |
| `RESOURCE_PAGE` | Read one bounded page of children from an existing ResMgr directory | Read-only |
| `IMPORT_SYSTEM` | Inspect meta-path hooks, path hooks and finder cache | Passive |
| `RUNTIME_HEALTH` | Read GC counters, recursion limit and thread metadata | Passive |
| `ENGINE_API` | Inventory already-loaded BigWorld and engine module exports | Passive |
| `RESOURCE_API` | Discover ResMgr and DataSection method surfaces | Passive |
| `ENGINE_TYPES` | Inspect loaded engine classes, bases, MRO, metaclasses and member names | Passive |
| `ENGINE_REGISTRIES` | Find registry/component/event/callback-like namespace names | Passive |
| `WOT_COMPONENTS` | Inspect loaded WoT component classes, inheritance, descriptors and bounded registry collections | Passive |
| `WOT_RUNTIME_LINKS` | Inspect loaded event, callback, subscription and resource-loading interfaces | Passive |
| `SCAN_LEVEL` | Execute the active semantic level plan, persist each observation, and advance only after a successful pass | Passive; unloaded imports remain disabled |
| `runtime_objects_probe` | Summarize existing globals in selected WoT modules and exact built-in containers | Passive; no heap walk or descriptor evaluation |
| `implementation_inventory_probe` | Capture loaded function code metadata and bounded bytecode representations | Passive; no callable execution |
| `PACKED_DISCOVER` | Discover ResMgr and DataSection API | Passive metadata read |
| `PACKED_INSPECT` | Inspect a bounded DataSection tree, preserving child index and duplicate names | Read-only |

`SCAN_MODULES` accepts `max_modules` and `import_unloaded`. The latter defaults
to false. A passive scan reports unloaded candidates as pending; it does not
silently import them. Use `IMPORT_ONE` for an explicit import.

## Eight semantic research levels

| Level | Subject | Main evidence |
|---|---|---|
| 1 | Architecture and functional domains | Runtime capabilities, importers, engine namespaces, service roots |
| 2 | Components, managers and services | Loaded module inventory, registrations and component relationships |
| 3 | Packages and namespaces | Package paths, namespace paths, importer origins and child modules |
| 4 | Python modules | Module namespaces, imports, origins, dependencies and native module exports |
| 5 | Types | Classes, bases, MRO, metaclasses, enums and constants |
| 6 | Members | Methods, properties, descriptors, signatures and attributes |
| 7 | Runtime objects | Existing instances, types, instance dictionaries and bounded relationships |
| 8 | Implementation | Code objects, constants, names, closures and bytecode |

The levels are semantic depth, not separate resource categories. BigWorld,
ResMgr, serialization, events and networking metadata can contribute evidence
to multiple levels.

The GUI's `SCAN_LEVEL` command currently runs these passive plans in order:
architecture probes at level 1; WoT component and runtime-link probes at level 2;
loaded-package enumeration at level 3; loaded-module inventory at level 4;
engine and WoT type inventories at level 5; runtime member/link metadata at level 6;
selected module-global object summaries at level 7; and loaded function
code-object metadata at level 8. Levels 7 and 8 are deliberately conservative:
they do not walk the arbitrary GC heap, evaluate properties, invoke callables,
or decompile every function. Their records must be treated as bounded observations,
not proof that every live object or code path has been discovered.

## BigWorld / ResMgr research

### Import system

Inspect the live values of `sys.meta_path`, `sys.path_hooks`,
`sys.path_importer_cache`, loaded module `__loader__`, `__file__` and
package `__path__`. Discover candidate resources through ResMgr only when
ResMgr is already loaded. Do not bootstrap the importer for discovery.

BigWorld's resource importer is a Python 2 PEP 302 mechanism. Static BigWorld
source is a reference; the running WoT client remains the authority for actual
runtime behavior.

### DataSection and PackedSection

PackedSection is a native DataSection implementation. Inspect through the
DataSection interface rather than expecting a separately visible Python class.

Preserve child order and duplicates using child indices and `childName(index)`.
Do not flatten sections into a dictionary. Record:
- resource path, node name and concrete Python type;
- child count, child index and child name;
- typed values only when a specific safe read operation is explicitly selected;
- per-field errors and truncation state;
- binary length, digest and short preview rather than large binary payloads.

The current tree probe has bounded item and depth budgets. The directory page
probe returns a `next_offset` for continuation. Call it again with the same
directory and returned offset to continue; do not automatically crawl the
entire VFS in one request.

## Evidence and relationships

Every stored observation should retain:
- source kind (`live_repl`, `static_reference`, or `local_resource`);
- source path / qualified name;
- observation timestamp and operation;
- status (`discovered`, `inspected`, `partial`, `failed`, `skipped`);
- confidence and truncation indicators;
- error details where available.

Useful relationship types include `imports`, `defines`, `inherits`,
`owns_component`, `registers_component`, `uses_descriptor`,
`subscribes_to`, `callbacks_to`, `loads_resource`, `serializes_with`,
`references` and `creates`.

A relationship inferred from static source must not be presented as a verified
live runtime relationship.

## Safety and load controls

- Do not use unbounded recursive resource crawls.
- Do not automatically import all candidates.
- Do not evaluate properties or descriptors.
- Do not enumerate the complete GC heap by default.
- Do not retain frame objects or arbitrary object graphs.
- Do not call functions to infer their behavior.
- Do not write to game resources or trigger gameplay actions.
- Keep REPL operations sequential and use small result pages.


### WoT component model probe

`WOT_COMPONENTS` checks only the listed modules that are already present in
`sys.modules`. Its defaults target the component framework and examples found
in the WoT reference scripts: `Component`, `ComponentController`,
`ComponentDescriptor`, `AutoProperty`, `DynamicScriptComponent`,
`ScriptComponent`, battleground component loading, and `PlayerAvatar`.

The result records class bases and MRO, direct class namespace member types,
descriptor protocol flags, and safe descriptor backing metadata such as
`fieldName` / `allowedType`. It also summarizes bounded collection contents
for globals whose names indicate components or registries (for example
`AVATAR_COMPONENTS`). It does not instantiate components, invoke descriptors,
read instance properties, execute registration functions, or import missing
modules. Missing modules are reported explicitly rather than treated as absent
from the client.


### WoT runtime links probe

`WOT_RUNTIME_LINKS` inspects already-loaded `BigWorld`, `Event`,
`PlayerEvents`, `Avatar`, component framework modules, and the resource
loading modules. It records:

- event/callback/subscription/resource-loading names in module and class
  namespaces;
- method code metadata (source filename, first line and argument names) when
  a Python function code object is directly available;
- class bases and MRO for event and loader types;
- bounded summaries of named registration/loader collections and known event
  object types.

The probe does not call event objects, register or unregister listeners, run
callbacks, load resources, or inspect arbitrary instance graphs. It does not
read callback subscriber lists from live instances. Missing modules are
reported separately; static reference findings are not promoted to live facts.
