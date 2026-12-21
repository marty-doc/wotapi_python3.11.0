# Full Scan coverage and Stop Scan

A Full Scan click now drains the complete pending live-module inventory instead of
stopping after a fixed number of passes or a fixed per-click module budget. Module
inspection remains serialized through the WoT REPL in batches of eight. A failed
batch is isolated into smaller requests, and a module that cannot tolerate deep
descriptor inspection receives the existing shallow fallback rather than stopping
the remaining queue.

The lvl4 inventory walks every path currently visible in `sys.path` and the
`__path__` values of loaded packages; the former 512-path and 20,000-candidate
truncations are removed. Newly imported packages trigger another inventory refresh.
Controlled imports continue in waves until no additional candidates are discovered
or every currently discovered candidate has been attempted. Results and import
statuses are checkpointed so a later Full Scan can retry failures and continue
pending module inspection.

The **Stop Scan** button requests cooperative cancellation. The current REPL
request is allowed to return and its response is persisted; no new REPL command is
sent after the next cancellation boundary. The pending/inspected/unavailable state
is saved before the scan exits. The REPL request timeout remains the maximum wait
for a command already in progress.

## Deliberate safety and storage boundaries

This removes arbitrary scan-count and per-click limits, not the protections that
keep the client and knowledge store usable:

- REPL requests remain serialized; batch size stays at eight modules.
- Only validated module names discovered from the live runtime/import paths are
  passed to a fixed Python 2.7 import wrapper. No model-generated source is run.
- Imports may execute module initialization code and can have game-client side
  effects; no exported game API callable is invoked by the scanner.
- A 64 MiB maximum REPL response and the 99 MB per-file knowledge limit remain.
  JSONL shards remain below 99 MB, and evidence is checkpointed incrementally.
- Resource research remains metadata-only: this change does not traverse the
  virtual file system or read arbitrary game resources.
- Static source files are discovery hints, not proof that a module is loaded or
  that an API exists in the running client.

Controlled imports are enabled by default for Full Scan in this configuration.
Set `research.controlled_imports_enabled=false` to disable imports while retaining
complete inspection of modules already loaded in the WoT runtime.


## Evidence shard growth

A configured `research.max_shards_per_level` value of `0` means unlimited
shard count. Each individual JSONL file remains capped by the existing 99 MB hard
limit and the configured shard target (90 MB by default). This avoids an arbitrary
aggregate capacity ceiling while keeping files independently portable and below
GitHub's per-file size limit. Positive values remain available for deployments
that intentionally want a finite shard count.
