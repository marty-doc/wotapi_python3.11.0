"""Read-only metadata catalog for the local decompiled WoT scripts ZIP.

The ZIP is the only source of decompiled client scripts. The generated gzip
catalog is a disposable local index, never an independent source of truth.
Archive code is never imported or executed.
"""
from __future__ import annotations

import gzip
import hashlib
import json
from pathlib import Path


class ClientReferenceCatalog:
    def __init__(self, path, source_archive=None):
        self.path = Path(path)
        self.source_archive = Path(source_archive) if source_archive else None
        self.data = {}
        self.modules = {}
        self.resources = []
        self.resources_by_extension = {}
        self.available = False
        self.error = None
        try:
            with gzip.open(self.path, "rt", encoding="utf-8") as stream:
                self.data = json.load(stream)
            self.modules = self.data.get("modules", {})
            self.resources = self.data.get("resources", [])
            if not isinstance(self.modules, dict):
                raise ValueError("catalog modules must be an object")
            if not isinstance(self.resources, list):
                raise ValueError("catalog resources must be an array")
            grouped = {}
            for item in self.resources:
                if not isinstance(item, dict):
                    continue
                extension = str(item.get("extension", "[unknown]"))
                grouped[extension] = grouped.get(extension, 0) + 1
            self.resources_by_extension = dict(sorted(grouped.items()))
            if self.source_archive is not None and not self.is_current():
                self.error = "catalog is stale relative to reference/scripts.zip"
                self.modules = {}
                self.resources = []
                self.resources_by_extension = {}
                return
            self.available = True
        except FileNotFoundError:
            self.error = "catalog file not found: %s" % self.path
        except Exception as exc:
            self.error = "catalog could not be loaded: %s" % exc

    def is_current(self):
        """Compare the generated index with the configured local ZIP input."""
        if self.source_archive is None:
            return True
        try:
            stat = self.source_archive.stat()
            source = self.data.get("source_archive", {})
            if not self.source_archive.is_file():
                return False
            if source.get("size_bytes") != stat.st_size or source.get("mtime_ns") != stat.st_mtime_ns:
                return False
            digest = hashlib.sha256()
            with self.source_archive.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            return digest.hexdigest() == source.get("sha256")
        except OSError:
            return False

    def describe(self, name):
        return self.modules.get(name) if self.available else None

    def prioritize(self, names):
        """Rank only names already observed in sys.modules by the live REPL."""
        unique = list(dict.fromkeys(names))

        def score(name):
            item = self.describe(name) or {}
            path = item.get("path", "")
            root = path.split("/", 1)[0]
            layer = {"client": 0, "common": 1, "client_common": 2}.get(root, 3)
            hub = min(int(item.get("imported_by_count", 0)), 1000)
            has_api = bool(item.get("symbols"))
            core = name in ("BigWorld", "ResMgr", "Math", "Avatar", "Vehicle", "Account", "constants")
            return (0 if core else 1, 0 if item else 1, layer, -hub,
                    0 if has_api else 1, name.lower())
        return sorted(unique, key=score)

    def planner_context(self, names, limit=32):
        rows = []
        for name in names[:limit]:
            item = self.describe(name)
            if not item:
                rows.append({"module": name, "reference": "not present in supplied scripts.zip"})
                continue
            rows.append({
                "module": name, "path": item.get("path"),
                "description": item.get("doc", ""),
                "imports": item.get("imports", [])[:32],
                "symbols": [
                    {
                        "kind": x.get("kind"),
                        "name": x.get("name"),
                        "qualname": x.get("qualname"),
                        "bases": x.get("bases", [])[:8],
                        "args": x.get("args", "")[:160],
                        "doc": x.get("doc", "")[:240],
                    }
                    for x in item.get("symbols", [])[:24]
                ],
                "imported_by_count": item.get("imported_by_count", 0),
            })
        return rows

    def summary(self):
        return {
            "available": self.available,
            "module_count": len(self.modules),
            "source_file_count": self.data.get("source_file_count", 0),
            "resource_count": len(self.resources),
            "resource_extension_counts": self.resources_by_extension,
            "roots": self.data.get("roots", {}),
            "source_archive": self.data.get("source_archive", {}),
            "error": self.error,
        }
