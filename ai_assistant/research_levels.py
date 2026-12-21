"""Canonical eight-level WoT runtime research hierarchy."""
from __future__ import annotations

LEVELS = (
    ("lvl1_architecture", "Architecture / functional domains"),
    ("lvl2_components", "Components, managers and services"),
    ("lvl3_packages", "Packages and namespaces"),
    ("lvl4_modules", "Python modules and module relationships"),
    ("lvl5_types", "Classes, functions, enums and constants"),
    ("lvl6_members", "Methods, properties, attributes and signatures"),
    ("lvl7_objects", "Runtime instances, state and relationships"),
    ("lvl8_implementation", "Function bodies, calls and execution details"),
)

LEVEL_IDS = tuple(item[0] for item in LEVELS)


def next_incomplete_level(statuses):
    """Return the first level not explicitly validated as complete."""
    for level_id in LEVEL_IDS:
        if statuses.get(level_id) != "complete":
            return level_id
    return None


def can_start(level_id, statuses):
    """Strict sequential gate: all preceding levels must be complete."""
    if level_id not in LEVEL_IDS:
        return False
    index = LEVEL_IDS.index(level_id)
    return all(statuses.get(previous) == "complete"
               for previous in LEVEL_IDS[:index])
