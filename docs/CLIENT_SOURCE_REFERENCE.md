# Decompiled WoT client reference

The only decompiled client source input is the user-provided local archive
`reference/scripts.zip`. The archive is not committed to Git and is never
extracted, imported or executed.

## Local setup

1. Place the archive at `reference/scripts.zip`, or set
   `paths.client_source_archive` in `config.json` to its local path.
2. The application builds `data/client_reference.json.gz` automatically
   before FULL SCAN when the archive is available. To build it manually:

   ```powershell
   py -3.11 tools\build_client_reference.py reference\scripts.zip data\client_reference.json.gz
   ```

`data/client_reference.json.gz` is a disposable derived index, not another
source archive. It records the ZIP's name, size, modification timestamp and
SHA-256. On startup/FULL SCAN the application checks that the index still
matches the configured ZIP and rebuilds it when stale. Legacy indexes without
source identity are treated as stale and regenerated from the ZIP.

The builder reads ZIP entries in place. It indexes supported `client`,
`common` and `client_common` Python source trees, including the common
`scripts/client`, `scripts/common` and `scripts/client_common` layout.
It records module paths, import edges, class/function names, docstrings,
qualified class methods, bases, signatures, hashes and reverse-import counts.
Unsafe paths, oversized entries, excessive compression ratios and duplicate
module names are skipped or rejected within explicit resource limits.

The catalog is used only as static guidance: it can rank module names already
observed in the live client's `sys.modules` and provide bounded source context
to Qwen. It cannot authorize imports, calls or generated REPL code. Runtime
claims must be confirmed by the serialized, read-only REPL. If
`reference/scripts.zip` is missing, invalid or cannot be indexed, the
application logs a warning and continues live REPL research without static
source hints.
