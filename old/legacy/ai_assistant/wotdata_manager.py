"""On-demand WOTDATA access facade.

The manager never materializes the knowledge base. It asks EvidenceStore for
small SQLite-indexed pages and individual payloads, with a bounded LRU cache.
"""
from __future__ import annotations

from collections import OrderedDict
from threading import RLock

from .store import CANONICAL_LEVELS


class WOTDataManager:
    PAGE_SIZE = 50
    MAX_PAGE_SIZE = 100

    def __init__(self, store, cache_records=64):
        self.store = store
        self.cache_records = max(0, int(cache_records))
        self._cache = OrderedDict()
        self._lock = RLock()

    def overview(self):
        """Compact tree metadata only; evidence payloads are not read."""
        summaries = self.store.level_summary()
        return {
            "levels": [
                {"id": level, "records": summaries[level]["records"]}
                for level in CANONICAL_LEVELS
            ],
            "legacy_levels": {
                key: value["records"]
                for key, value in summaries.items()
                if key not in CANONICAL_LEVELS and value["records"]
            },
            "total_records": sum(summaries[key]["records"] for key in summaries),
        }

    def page(self, level, cursor=0, limit=PAGE_SIZE):
        """Fetch a bounded page; each returned record is read by indexed offset."""
        limit = max(1, min(int(limit), self.MAX_PAGE_SIZE))
        rows, next_cursor = self.store.page_level(level, cursor, limit)
        with self._lock:
            for row in rows:
                self._remember(row)
        return {"items": rows, "next_cursor": next_cursor,
                "has_more": len(rows) == limit}

    def get(self, evidence_id):
        key = str(evidence_id)
        with self._lock:
            if key in self._cache:
                self._cache.move_to_end(key)
                return dict(self._cache[key])
        row = self.store.get(key)
        if row is None:
            return None
        with self._lock:
            self._remember(row)
        return dict(row)

    def _remember(self, row):
        if not self.cache_records:
            return
        key = str(row["id"])
        self._cache[key] = dict(row)
        self._cache.move_to_end(key)
        while len(self._cache) > self.cache_records:
            self._cache.popitem(last=False)

    def invalidate(self, evidence_id=None):
        with self._lock:
            if evidence_id is None:
                self._cache.clear()
            else:
                self._cache.pop(str(evidence_id), None)

    def stats(self):
        return {"overview": self.overview(),
                "cache_records": len(self._cache),
                "cache_limit": self.cache_records}
