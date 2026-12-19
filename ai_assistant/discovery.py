"""Static dependency-graph ranking constrained to live-observed WoT modules.

The archive is advisory only: this module never imports or probes a client module.
"""
from __future__ import annotations

CORE_MODULES = (
    "BigWorld", "ResMgr", "Math", "GUI", "Keys", "InputHandler",
    "WorldEditor", "Vehicle", "Avatar", "Account", "PlayerEvents",
    "sys", "inspect", "types", "gc", "traceback", "dis", "pydoc",
    "logging", "threading", "weakref", "collections", "json", "ast",
    "pkgutil", "code",
)
MODULE_PREFIXES = (
    "BigWorld.", "ResMgr.", "gui.", "helpers.", "vehicle.", "account.",
    "battle.", "lobby.", "messenger.", "items.", "constants.", "debug.",
    "PlayerEvents.",
)


def _resolve_import(name, observed, catalog):
    if name in observed:
        return name
    parts = name.split(".")
    while len(parts) > 1:
        parts.pop()
        candidate = ".".join(parts)
        if candidate in observed and candidate in catalog:
            return candidate
    return None


def rank_observed_modules(names, catalog):
    """Rank only names supplied by the live REPL inventory.

    Static reverse edges estimate architectural centrality; edges between
    observed modules receive extra weight. No new module name is ever added.
    """
    unique = set(name for name in names if isinstance(name, str) and name)
    base = sorted(unique, key=lambda name: name.lower())
    observed = set(base)
    if catalog is None or not getattr(catalog, "available", False):
        return base

    modules = getattr(catalog, "modules", {})
    inbound = dict((name, 0) for name in observed)
    observed_dependencies = dict((name, set()) for name in observed)

    for source in observed:
        item = modules.get(source)
        if not isinstance(item, dict):
            continue
        for raw in item.get("imports", []):
            if not isinstance(raw, str):
                continue
            target = _resolve_import(raw, observed, modules)
            if target and target != source:
                inbound[target] += 1
                observed_dependencies[source].add(target)

    core_rank = dict((name, index) for index, name in enumerate(CORE_MODULES))

    def score(name):
        item = modules.get(name, {})
        if not isinstance(item, dict):
            item = {}
        symbols = item.get("symbols", [])
        static_hub = min(int(item.get("imported_by_count", 0) or 0), 10000)
        runtime_hub = inbound.get(name, 0)
        linked = len(observed_dependencies.get(name, ()))
        api_surface = min(len(symbols) if isinstance(symbols, list) else 0, 100)
        # Contract richness is a prioritization hint only. It never creates a
        # module, a symbol, or a knowledge fact absent from live REPL output.
        contract = item.get("contract_metadata", {})
        if not isinstance(contract, dict):
            contract = {}
        contract_surface = (
            4 * len(contract.get("schemas", [])) +
            3 * len(contract.get("enums", [])) +
            3 * len(contract.get("command_maps", [])) +
            2 * len(contract.get("descriptors", [])) +
            2 * len(contract.get("request_classes", [])) +
            len(contract.get("event_names", [])) +
            len(contract.get("serialization_fields", []))
        )
        contract_surface = min(contract_surface, 1000)
        if name in core_rank:
            priority = (0, core_rank[name])
        elif any(name.startswith(prefix) for prefix in MODULE_PREFIXES):
            priority = (1, 0)
        else:
            priority = (2, 0)
        return (
            priority,
            -runtime_hub,
            -static_hub,
            -linked,
            -contract_surface,
            -api_surface,
            name.lower(),
        )

    return sorted(base, key=score)


def graph_summary(names, catalog):
    ordered = rank_observed_modules(names, catalog)
    observed = set(ordered)
    modules = getattr(catalog, "modules", {}) if catalog else {}
    matched = sum(1 for name in observed if name in modules)
    return {
        "observed_modules": len(observed),
        "catalog_matches": matched,
        "catalog_coverage": round(matched / float(len(observed) or 1), 4),
        "ranked_modules": ordered,
        "scope": "live sys.modules names only; static graph does not authorize imports",
    }
