"""Dependency-free validation for WOTDATA v2 primary records."""
from __future__ import annotations

from datetime import datetime
from typing import Any

LEVELS = {
    "lvl1_architecture", "lvl2_components", "lvl3_packages", "lvl4_modules",
    "lvl5_types", "lvl6_members", "lvl7_objects", "lvl8_implementation",
}
SOURCE_KINDS = {"live_repl", "local_static", "static_reference"}
EVIDENCE_STATUSES = {"discovered", "inspected", "partial", "unavailable", "failed"}
SCAN_STATUSES = {"running", "completed", "partial", "failed", "interrupted"}


class WOTDataValidationError(ValueError):
    """Raised when a WOTDATA record violates the v2 contract."""


def _required(record: dict[str, Any], fields: tuple[str, ...]) -> None:
    missing = [field for field in fields if field not in record]
    if missing:
        raise WOTDataValidationError(f"Missing required fields: {', '.join(missing)}")


def _timestamp(value: Any, field: str) -> None:
    if not isinstance(value, str):
        raise WOTDataValidationError(f"{field} must be an ISO-8601 string")
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise WOTDataValidationError(f"{field} must be an ISO-8601 string") from exc


def validate_record(record: dict[str, Any], expected_type: str | None = None) -> dict[str, Any]:
    if not isinstance(record, dict):
        raise WOTDataValidationError("Record must be a JSON object")
    kind = record.get("record_type")
    if expected_type and kind != expected_type:
        raise WOTDataValidationError(f"Expected {expected_type}, got {kind!r}")
    if record.get("schema_version") != 1:
        raise WOTDataValidationError("Unsupported or missing schema_version")
    if not isinstance(record.get("id"), str) or not record["id"]:
        raise WOTDataValidationError("id must be a non-empty string")

    if kind == "Entity":
        _required(record, ("entity_type", "qualified_name", "level", "name",
                           "metadata", "created_at", "updated_at"))
        if record["level"] not in LEVELS:
            raise WOTDataValidationError("Invalid Entity level")
        if not all(isinstance(record[key], str) and record[key]
                   for key in ("entity_type", "qualified_name", "name")):
            raise WOTDataValidationError("Entity names and type must be non-empty strings")
        if not isinstance(record["metadata"], dict):
            raise WOTDataValidationError("Entity metadata must be an object")
        _timestamp(record["created_at"], "created_at")
        _timestamp(record["updated_at"], "updated_at")
    elif kind == "Evidence":
        _required(record, ("entity_id", "source", "scanner", "level", "status",
                           "observed_at", "data"))
        if not isinstance(record["entity_id"], str) or not record["entity_id"]:
            raise WOTDataValidationError("entity_id must be a non-empty string")
        if not isinstance(record["source"], dict) or record["source"].get("kind") not in SOURCE_KINDS:
            raise WOTDataValidationError("Invalid Evidence source.kind")
        if not isinstance(record["scanner"], dict) or not record["scanner"].get("name") or not record["scanner"].get("version"):
            raise WOTDataValidationError("Evidence scanner requires name and version")
        if record["level"] not in LEVELS or record["status"] not in EVIDENCE_STATUSES:
            raise WOTDataValidationError("Invalid Evidence level or status")
        if not isinstance(record["data"], dict):
            raise WOTDataValidationError("Evidence data must be an object")
        _timestamp(record["observed_at"], "observed_at")
    elif kind == "Relation":
        _required(record, ("source_entity_id", "target_entity_id", "relation_type",
                           "level", "evidence_ids", "metadata"))
        if record["level"] not in LEVELS:
            raise WOTDataValidationError("Invalid Relation level")
        if not all(isinstance(record[key], str) and record[key]
                   for key in ("source_entity_id", "target_entity_id", "relation_type")):
            raise WOTDataValidationError("Relation endpoints and type must be non-empty strings")
        if not isinstance(record["evidence_ids"], list) or not all(
            isinstance(item, str) and item for item in record["evidence_ids"]
        ):
            raise WOTDataValidationError("evidence_ids must be a list of non-empty strings")
        if len(set(record["evidence_ids"])) != len(record["evidence_ids"]):
            raise WOTDataValidationError("evidence_ids must be unique")
        if not isinstance(record["metadata"], dict):
            raise WOTDataValidationError("Relation metadata must be an object")
    elif kind == "ScanRun":
        _required(record, ("scanner", "level", "status", "started_at", "statistics"))
        if record["level"] not in LEVELS or record["status"] not in SCAN_STATUSES:
            raise WOTDataValidationError("Invalid ScanRun level or status")
        if not isinstance(record["scanner"], dict) or not record["scanner"].get("name") or not record["scanner"].get("version"):
            raise WOTDataValidationError("ScanRun scanner requires name and version")
        if not isinstance(record["statistics"], dict):
            raise WOTDataValidationError("ScanRun statistics must be an object")
        _timestamp(record["started_at"], "started_at")
        if record.get("finished_at") is not None:
            _timestamp(record["finished_at"], "finished_at")
    else:
        raise WOTDataValidationError(f"Unknown record_type: {kind!r}")
    return record
