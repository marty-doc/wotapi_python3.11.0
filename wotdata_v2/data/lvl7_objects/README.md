# lvl7_objects

Live runtime instances and observed object relationships. Static declarations alone do not establish runtime instances.

The storage engine will create `entities/`, `evidence/<source_kind>/`, and `relations/` here when this level first receives records. Each record family uses numbered JSONL shards, each no larger than 99,000,000 bytes.
