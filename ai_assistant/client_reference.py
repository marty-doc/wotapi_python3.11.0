"""Read-only metadata catalog for the local decompiled WoT scripts ZIP.

The ZIP is the only source of decompiled client scripts. The generated gzip
catalog is a disposable local index, never an independent source of truth.
Archive code is never imported or executed.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import os
from pathlib import Path

CATALOG_SCHEMA_VERSION = 8


def _bounded_contract_context(value):
    """Keep planner prompts compact while retaining every contract category."""
    if not isinstance(value, dict):
        return {}
    result = {}
    limits = {
        "enums": 12, "serialization_fields": 24, "model_field_types": 24,
        "schemas": 12, "serializer_symbols": 24, "command_maps": 8,
        "event_names": 32, "event_api_symbols": 24, "request_classes": 12,
        "request_methods": 24, "descriptors": 12, "relation_hints": 32,
    }
    for key, limit in limits.items():
        rows = value.get(key, [])
        if not isinstance(rows, list):
            continue
        bounded = []
        for row in rows[:limit]:
            if isinstance(row, dict):
                item = dict(row)
                if isinstance(item.get("members"), list):
                    item["members"] = item["members"][:24]
                if isinstance(item.get("literal_pairs"), list):
                    item["literal_pairs"] = item["literal_pairs"][:32]
                if isinstance(item.get("declarations"), list):
                    item["declarations"] = item["declarations"][:16]
                if isinstance(item.get("protocol"), list):
                    item["protocol"] = item["protocol"][:8]
                bounded.append(item)
            elif isinstance(row, (str, int, float, bool)):
                bounded.append(row)
        result[key] = bounded
    return result


class ClientReferenceCatalog:
    def __init__(self, path, source_archive=None, source_roots=None):
        self.path = Path(path)
        self.source_archive = Path(source_archive) if source_archive else None
        self.source_roots = [Path(root).expanduser() for root in (source_roots or [])]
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
            if (self.source_archive is not None or self.source_roots) and not self.is_current():
                self.error = "catalog is stale relative to configured reference sources"
                self.modules = {}
                self.resources = []
                self.resources_by_extension = {}
                return
            self.available = True
        except FileNotFoundError:
            self.error = "catalog file not found: %s" % self.path
        except Exception as exc:
            self.error = "catalog could not be loaded: %s" % exc

    @staticmethod
    def _root_fingerprint(root):
        if not root.is_dir():
            return {"root": str(root.resolve()), "available": False,
                    "file_count": 0, "fingerprint": None}
        digest = hashlib.sha256()
        count = 0
        for current, dirs, files in os.walk(str(root), followlinks=False):
            dirs[:] = sorted(
                name for name in dirs
                if name not in (".git", "__pycache__", ".svn")
                and not (Path(current) / name).is_symlink()
            )
            for name in sorted(files):
                path = Path(current) / name
                if path.is_symlink():
                    continue
                try:
                    stat = path.stat()
                    relative = path.relative_to(root).as_posix()
                except OSError:
                    continue
                stamp = getattr(stat, "st_mtime_ns", int(stat.st_mtime * 1000000000))
                digest.update(("%s\\0%d\\0%d\\n" % (relative, stat.st_size, stamp)).encode("utf-8", "replace"))
                count += 1
        return {"root": str(root.resolve()), "available": True,
                "file_count": count, "fingerprint": digest.hexdigest()}

    def is_current(self):
        """Compare the generated index with every configured local reference input."""
        try:
            if (self.source_archive is not None or self.source_roots) and self.data.get("schema_version") != CATALOG_SCHEMA_VERSION:
                return False
            if self.source_archive is not None:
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
                if digest.hexdigest() != source.get("sha256"):
                    return False
            if self.source_roots:
                expected_roots = self.data.get("directory_sources", [])
                current_roots = [self._root_fingerprint(root) for root in self.source_roots]
                if current_roots != expected_roots:
                    return False
            return True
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
                rows.append({"module": name, "reference": "not present in configured reference sources"})
                continue
            rows.append({
                "module": name, "path": item.get("path"),
                "source_origin": item.get("source_origin", "archive"),
                "description": item.get("doc", ""),
                "imports": item.get("imports", [])[:32],
                "symbol_count": item.get("symbol_count", len(item.get("symbols", []))),
                "class_count": item.get("class_count", 0),
                "function_count": item.get("function_count", 0),
                "api_metadata": item.get("api_metadata", {}),
                "contract_metadata": _bounded_contract_context(item.get("contract_metadata", {})),
                "constants": item.get("constants", [])[:32],
                "class_attributes": item.get("class_attributes", [])[:48],
                "symbols": [
                    {
                        "kind": x.get("kind"),
                        "name": x.get("name"),
                        "qualname": x.get("qualname"),
                        "bases": x.get("bases", [])[:8],
                        "args": x.get("args", "")[:320],
                        "signature": x.get("signature", "")[:800],
                        "argument_names": x.get("argument_names", [])[:32],
                        "parameters": x.get("parameters", [])[:32],
                        "return_annotation": x.get("return_annotation"),
                        "decorators": x.get("decorators", []),
                        "owner": x.get("owner"),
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
            "schema_version": self.data.get("schema_version", 0),
            "source_file_count": self.data.get("source_file_count", 0),
            "directory_module_count": self.data.get("directory_module_count", 0),
            "archive_module_count": self.data.get("archive_module_count", 0),
            "symbol_count": sum(int(item.get("symbol_count", len(item.get("symbols", []))))
                                for item in self.modules.values() if isinstance(item, dict)),
            "class_count": sum(int(item.get("class_count", 0))
                               for item in self.modules.values() if isinstance(item, dict)),
            "function_count": sum(int(item.get("function_count", 0))
                                  for item in self.modules.values() if isinstance(item, dict)),
            "constant_count": sum(len(item.get("constants", []))
                                  for item in self.modules.values() if isinstance(item, dict)),
            "enum_count": sum(len(item.get("contract_metadata", {}).get("enums", []))
                              for item in self.modules.values() if isinstance(item, dict)),
            "schema_count": sum(len(item.get("contract_metadata", {}).get("schemas", []))
                                for item in self.modules.values() if isinstance(item, dict)),
            "descriptor_count": sum(len(item.get("contract_metadata", {}).get("descriptors", []))
                                    for item in self.modules.values() if isinstance(item, dict)),
            "command_map_count": sum(len(item.get("contract_metadata", {}).get("command_maps", []))
                                     for item in self.modules.values() if isinstance(item, dict)),
            "request_class_count": sum(len(item.get("contract_metadata", {}).get("request_classes", []))
                                       for item in self.modules.values() if isinstance(item, dict)),
            "resource_count": len(self.resources),
            "resource_extension_counts": self.resources_by_extension,
            "roots": self.data.get("roots", {}),
            "source_archive": self.data.get("source_archive", {}),
            "error": self.error,
        }
