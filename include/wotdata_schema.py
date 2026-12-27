"""Versioned, source-aware record schemas for WOTDATA.

Entities describe identity. Evidence stores observations from independent
sources. Relations store graph edges independently from both.
"""
import hashlib
import json
from datetime import datetime, timezone


SCHEMA_VERSION = 1
SOURCE_KINDS = frozenset(("local_static", "live_repl", "static_reference"))
EVIDENCE_STATUSES = frozenset((
    "discovered", "inspected", "partial", "unavailable", "failed"
))


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def _required_text(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("%s must be a non-empty string" % field)
    if "\n" in value or "\r" in value:
        raise ValueError("%s must not contain line breaks" % field)
    return value.strip()


def _canonical_hash(value):
    payload = json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def make_entity(entity_type, qualified_name, level, name=None,
                parent_id=None, metadata=None, created_at=None,
                updated_at=None):
    """Build a stable logical entity; source-specific facts do not belong here."""
    entity_type = _required_text(entity_type, "entity_type").lower()
    qualified_name = _required_text(qualified_name, "qualified_name")
    level = _required_text(level, "level")
    if parent_id is not None:
        parent_id = _required_text(parent_id, "parent_id")
    if metadata is not None and not isinstance(metadata, dict):
        raise TypeError("metadata must be a dictionary")
    timestamp = created_at or utc_now()
    return {
        "schema_version": SCHEMA_VERSION,
        "record_type": "Entity",
        "id": "entity:%s:%s" % (entity_type, qualified_name),
        "entity_type": entity_type,
        "qualified_name": qualified_name,
        "name": _required_text(name, "name") if name else qualified_name.rsplit(".", 1)[-1],
        "level": level,
        "parent_id": parent_id,
        "metadata": dict(metadata or {}),
        "created_at": timestamp,
        "updated_at": updated_at or timestamp,
    }


def validate_entity(record):
    if not isinstance(record, dict):
        raise TypeError("Entity must be a dictionary")
    if record.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("Unsupported Entity schema version")
    for field in ("id", "entity_type", "qualified_name", "level"):
        _required_text(record.get(field), field)
    expected = "entity:%s:%s" % (
        record["entity_type"].lower(), record["qualified_name"]
    )
    if record["id"] != expected:
        raise ValueError("Entity id does not match its stable identity")
    if record.get("record_type") != "Entity":
        raise ValueError("record_type must be Entity")
    if not isinstance(record.get("metadata", {}), dict):
        raise TypeError("Entity metadata must be a dictionary")
    return record


def make_evidence(entity_id, source, scanner, level, data=None,
                  status="discovered", scan_run_id=None, observed_at=None,
                  evidence_key=None):
    """Build an idempotent observation linked to one entity and one source."""
    entity_id = _required_text(entity_id, "entity_id")
    level = _required_text(level, "level")
    if (not isinstance(source, dict) or
            not isinstance(source.get("kind"), str) or
            source.get("kind") not in SOURCE_KINDS):
        raise ValueError("source.kind must be one of %s" % sorted(SOURCE_KINDS))
    if not isinstance(scanner, dict):
        raise ValueError("scanner must be a dictionary")
    _required_text(scanner.get("name"), "scanner.name")
    if not isinstance(status, str) or status not in EVIDENCE_STATUSES:
        raise ValueError("Unsupported evidence status: %s" % status)
    if data is not None and not isinstance(data, dict):
        raise TypeError("data must be a dictionary")
    if scan_run_id is not None:
        scan_run_id = _required_text(scan_run_id, "scan_run_id")
    identity = {
        "entity_id": entity_id,
        "source": source,
        "scanner": scanner,
        "level": level,
        "scan_run_id": scan_run_id,
        "evidence_key": evidence_key,
        "data": dict(data or {}),
    }
    evidence_id = "evidence:" + _canonical_hash(identity)[:32]
    return {
        "schema_version": SCHEMA_VERSION,
        "record_type": "Evidence",
        "id": evidence_id,
        "entity_id": entity_id,
        "source": dict(source),
        "scanner": dict(scanner),
        "level": level,
        "status": status,
        "scan_run_id": scan_run_id,
        "evidence_key": evidence_key,
        "observed_at": observed_at or utc_now(),
        "data": dict(data or {}),
    }


def validate_evidence(record):
    if not isinstance(record, dict):
        raise TypeError("Evidence must be a dictionary")
    if record.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("Unsupported Evidence schema version")
    if record.get("record_type") != "Evidence":
        raise ValueError("record_type must be Evidence")
    for field in ("id", "entity_id", "level", "status"):
        _required_text(record.get(field), field)
    source = record.get("source")
    scanner = record.get("scanner")
    if (not isinstance(source, dict) or
            not isinstance(source.get("kind"), str) or
            source.get("kind") not in SOURCE_KINDS):
        raise ValueError("Evidence has an invalid source")
    if not isinstance(scanner, dict):
        raise ValueError("Evidence has an invalid scanner")
    _required_text(scanner.get("name"), "scanner.name")
    if (not isinstance(record["status"], str) or
            record["status"] not in EVIDENCE_STATUSES):
        raise ValueError("Evidence has an invalid status")
    if not isinstance(record.get("data", {}), dict):
        raise TypeError("Evidence data must be a dictionary")
    identity = {
        "entity_id": record["entity_id"],
        "source": source,
        "scanner": scanner,
        "level": record["level"],
        "scan_run_id": record.get("scan_run_id"),
        "evidence_key": record.get("evidence_key"),
        "data": dict(record.get("data", {})),
    }
    expected = "evidence:" + _canonical_hash(identity)[:32]
    if record["id"] != expected:
        raise ValueError("Evidence id does not match its observation identity")
    return record


def make_relation(source_entity_id, target_entity_id, relation_type,
                  level, evidence_ids=None, metadata=None):
    """Build a stable directed graph edge with independent evidence links."""
    source_entity_id = _required_text(source_entity_id, "source_entity_id")
    target_entity_id = _required_text(target_entity_id, "target_entity_id")
    relation_type = _required_text(relation_type, "relation_type").lower()
    level = _required_text(level, "level")
    if source_entity_id == target_entity_id and relation_type != "references":
        raise ValueError("Self-relations are not allowed for this relation type")
    if evidence_ids is None:
        evidence_ids = []
    if not isinstance(evidence_ids, (list, tuple)):
        raise TypeError("evidence_ids must be a list or tuple")
    normalized_evidence = sorted(set(
        _required_text(item, "evidence_id") for item in evidence_ids
    ))
    if metadata is not None and not isinstance(metadata, dict):
        raise TypeError("metadata must be a dictionary")
    identity = {
        "source_entity_id": source_entity_id,
        "target_entity_id": target_entity_id,
        "relation_type": relation_type,
    }
    return {
        "schema_version": SCHEMA_VERSION,
        "record_type": "Relation",
        "id": "relation:" + _canonical_hash(identity)[:32],
        "source_entity_id": source_entity_id,
        "target_entity_id": target_entity_id,
        "relation_type": relation_type,
        "level": level,
        "evidence_ids": normalized_evidence,
        "metadata": dict(metadata or {}),
    }


def validate_relation(record):
    if not isinstance(record, dict):
        raise TypeError("Relation must be a dictionary")
    if record.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("Unsupported Relation schema version")
    for field in ("id", "source_entity_id", "target_entity_id",
                  "relation_type", "level"):
        _required_text(record.get(field), field)
    if record.get("record_type") != "Relation":
        raise ValueError("record_type must be Relation")
    evidence_ids = record.get("evidence_ids", [])
    if not isinstance(evidence_ids, list):
        raise TypeError("Relation evidence_ids must be a list")
    for evidence_id in evidence_ids:
        _required_text(evidence_id, "evidence_id")
    if not isinstance(record.get("metadata", {}), dict):
        raise TypeError("Relation metadata must be a dictionary")
    identity = {
        "source_entity_id": record["source_entity_id"],
        "target_entity_id": record["target_entity_id"],
        "relation_type": record["relation_type"],
    }
    expected = "relation:" + _canonical_hash(identity)[:32]
    if record["id"] != expected:
        raise ValueError("Relation id does not match its graph edge")
    return record
