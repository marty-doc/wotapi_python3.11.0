# Controlled import discovery

FULL SCAN first inventories modules already present in `sys.modules` and
candidates visible through the client's import paths. Those are different facts:
a discovered filename is not proof that the module can be imported.

Controlled import is opt-in through `research.controlled_imports_enabled`.
When enabled, the scanner attempts one validated candidate per REPL request,
records success or the exact import error, and continues after failures.
The REPL command is a fixed Python 2.7-compatible wrapper; module names are
quoted data, not executable model output. The wrapper does not call exported
module functions or inspect game objects by invoking them.

After the import pass, the scanner refreshes the runtime inventory. This
captures modules loaded as import side effects and leaves them queued for normal
module inspection on a subsequent FULL SCAN. The import queue and statuses are
checkpointed under `wotdata/_index/import_discovery_state.json`.

Imports can still have side effects or block inside the game client. Therefore
the default is disabled, the per-click budget is bounded, and the REPL timeout
remains the hard request timeout. Enable only when the client is in a suitable
state. A failed import is not proof that a module does not exist; it may require
a different client state or dependencies and failed imports are eligible for retry on a later FULL SCAN.

Static source catalogs and `sys.path` enumeration are discovery hints. Only a
successful live import is marked runtime-verified. `sys.builtin_module_names`
is not treated as a complete native/C++ module inventory.
