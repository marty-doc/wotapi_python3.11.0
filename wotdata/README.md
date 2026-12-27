# Unified WOTDATA

This is the single knowledge-base root used by the unified WoT Scanner.
Both local static evidence from the prepared project `res/` tree and live
runtime evidence from the WoT REPL are written here through one collector and
one single-writer manager process.

## Rules

- UTF-8 `.md`, `.json`, and `.jsonl` files only.
- Maximum individual file size: 99,000,000 bytes.
- JSONL records are never split across shards.
- Unlimited directories and numbered shards.
- Primary records are authoritative; indexes are rebuildable.
- One manager process owns every write.
- Each Evidence record retains source, scanner version, status, and timestamp.
- Static source declarations are not proof of live runtime objects.
- Failed, partial, unavailable, and truncated observations remain visible.

## Layout

```
wotdata/
  manifest.json
  schemas.json
  data/
    lvl1_architecture/
    lvl2_components/
    lvl3_packages/
    lvl4_modules/
    lvl5_types/
    lvl6_members/
    lvl7_objects/
    lvl8_implementation/
  indexes/
  scan_runs/
  documentation/
  exports/
```

## Record model

- **Entity** — stable identity of a package, module, class, member, function,
  resource, component, or observation target.
- **Evidence** — source-specific observation linked to an Entity.
- **Relation** — typed relationship between two Entities.
- **ScanRun** — level execution history, counters, and checkpoints.

The same logical Entity can have local-static and live-REPL Evidence. Evidence
is not merged across sources; provenance and disagreements are preserved.

## Sources

- `local_static`: read-only analysis of project `res/`.
- `live_repl`: observations from the running WoT Python 2.7 client.
- `static_reference`: historical projects and documentation; never treated
  as current runtime truth without confirmation.

## Full-scan policy

The eight semantic levels run in order. Each level combines the local source
pass with the corresponding REPL pass. Level 4 inspects loaded modules first,
then imports unloaded candidates sequentially in bounded batches. If imports
remain, the level stays partial and can be continued. No arbitrary callbacks,
properties, or game functions are invoked for inspection.

The prior legacy and v2 knowledge stores are not active databases. Their
historical commits remain in Git history. This folder starts clean for the new
full scan.
