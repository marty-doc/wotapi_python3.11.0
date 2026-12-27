# WOTDATA v2 file format and recovery rules

## Allowed persistent files

Only UTF-8 `.md`, `.json`, and `.jsonl` files belong to the shareable database tree. The maximum size of every individual file is 99,000,000 bytes.

## JSONL

Each line is one complete JSON object followed by a newline. A record is never split. Before appending, the writer measures the UTF-8 byte length and rotates to the next numbered shard when needed.

Shard names use a numeric suffix. Existing shards are append-only; the writer does not silently overwrite old shards.

## JSON and atomic replacement

JSON manifests and index snapshots are written to temporary files in the parent directory outside the WOTDATA root, then atomically replaced into the target path. This keeps transient temporary files out of the shareable knowledge base.

## Index freshness

Index manifests record the relative paths and byte sizes of all primary JSONL shards. On startup, the manager compares this snapshot with the current shard inventory. If any shard was added, removed, or changed size, the index is treated as stale and rebuilt from primary data.

This is an append-oriented freshness check. SHA-256 validation is a separate integrity operation and is not a substitute for the index freshness check.

## Recovery

Primary JSONL records are authoritative. A missing or stale index is rebuilt. Invalid JSONL lines and oversized files raise explicit errors; the writer does not silently truncate or discard damaged source files.
