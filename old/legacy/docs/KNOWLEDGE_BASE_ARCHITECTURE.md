# Knowledge base architecture and storage contract

Version: 1.2

- UTF-8 JSONL is the canonical durable source for evidence and facts.
- The only admissible knowledge evidence is a response actually returned by the live WoT REPL. Static archives, decompiled source text, source catalogs, generated prompts and AI guesses are not evidence.
- SQLite is a rebuildable local index, not a second payload store.
- Evidence IDs remain stable; equal content may share embeddings but not observation identity.
- BGE vectors use little-endian float32 BLOBs with dimension and norm metadata.
- FTS5 lexical candidates are combined with a bounded recent-vector candidate pool; cosine scores and lexical ranks use reciprocal-rank fusion.
- Search can filter by research level before vector scoring; the candidate budget is configurable and capped.
- Qwen analysis skips unchanged evidence IDs/content hashes.
- Compaction writes a separate snapshot and never mutates the live source.

| Quota | Limit |
|---|---:|
| Hard file ceiling | 99,000,000 bytes |
| JSONL segment target | 90,000,000 bytes |
| Evidence levels | 5 |
| Evidence segments per level | No fixed count; shard by byte ceiling |
| Active fact segments | 2 |
| Markdown report | 5,000,000 bytes |

## Layout
```text
wotdata/
  lvl1_executable/ ... lvl5_data_resources/  # five logical research levels; see RESEARCH_HIERARCHY.md
  ai_knowledge/facts/manifest.json
  ai_knowledge/facts/generation_NNNNNN/facts_*.jsonl
  ai_knowledge/research_report.md
  _index/knowledge.sqlite3       # metadata, hashes, JSONL byte offsets
  _index/semantic.sqlite3        # float32 vectors, FTS5, level and provenance joins
  _index/full_scan_state.json
```

## Evidence and migration
SQLite stores ID, level, timestamp, source, content hash, relative JSONL path, byte offset and byte length. Response bodies remain only in JSONL. A legacy index or missing index is rebuilt from unchanged JSONL. Routine reads seek directly to the saved byte range.

## Deduplication and provenance
- SHA-256 content hashes cover level, source and response.
- Distinct observation IDs remain separate even when payloads match.
- Duplicate payloads share one embedding; a join table maps it to all source evidence IDs.
- Observed qualified symbols and extracted facts retain links to source evidence IDs.
- Symbol names are hints, not proof of runtime availability or callability.

## Search and incremental analysis
Legacy JSON vectors migrate to float32 BLOBs without rewriting evidence. Each vector stores dimension and norm. FTS5 and cosine results are fused by reciprocal rank; semantic-only fallback is used when FTS5 is unavailable. An analysis-state cache stores the last content hash per evidence ID. Unchanged rows are skipped; changed rows are reanalyzed.

## Safe compaction
```powershell
py -3.11 tools\compact_knowledge.py --source wotdata --output wotdata_compacted
```
The tool validates JSONL and hashes, merges exact duplicate payloads into a separate snapshot, and writes original-ID metadata mappings. It never changes the source or overwrites an existing destination. If unique content exceeds two segments, staging is discarded.

## GitHub export
```powershell
py -3.11 tools\export_knowledge.py --source wotdata --output knowledge_base
```
The exporter validates JSONL, fact checksums, quotas, sizes and hashes. SQLite, WAL, embeddings, logs, checkpoints, caches and source archives are excluded. Upload only the curated snapshot.


## Navigation and bounded retrieval
The desktop search can be restricted to one of the five research levels. The semantic
candidate budget defaults to 5,000 and is capped at 20,000; lexical matches are considered
first, then the newest indexed chunks fill the remaining budget. This is a bounded,
approximate retrieval strategy, not an exact nearest-neighbour guarantee. Set
research.semantic_candidate_limit and research.hybrid_search in config.json.
The symbol catalog is an index of names seen in evidence, not proof that a symbol is
available or callable in the live client.

## Operational diagnostics
Run py -3.11 tools\inspect_knowledge.py --root wotdata for a read-only integrity
and capacity report. It streams JSONL files and reports per-level counts, sizes, hashes
and malformed records. It never repairs or deletes source evidence.


## Strict REPL-only evidence boundary

`scripts.zip` and extracted source roots are advisory scanner inputs only.
They may be used to rank names already observed in the live REPL, resolve
`co_filename` paths in memory, and help the scanner choose what to inspect.
They must never be written to the evidence JSONL, embedded into semantic
search, analyzed into facts, or exported as knowledge.

The evidence store rejects the legacy static-only source labels
`static-client-reference-catalog`, `catalog-context:*` and
`python-source-module:*`. Historical rows with those labels are retained in
their original JSONL shards for audit/no-loss purposes, but normal evidence
reads and incremental analysis exclude them. Legacy semantic chunks beginning
with `STATIC_WOT_CLIENT_CATALOG` are removed from the active semantic index
when it opens; original evidence JSONL is not modified.

A static symbol or declaration is only a research hint. It becomes knowledge
only after a fresh REPL response independently exposes or confirms it. Store
the exact REPL response and its request provenance; retain confidence and
unknown status where REPL cannot confirm a hint.
