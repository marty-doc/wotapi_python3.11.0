"""Deterministic validation and deduplication for model-extracted knowledge."""
from __future__ import annotations

import hashlib
import re

_SPACE = re.compile(r"\s+")


def _clean(value, limit=1000):
    if not isinstance(value, str):
        return ""
    return _SPACE.sub(" ", value).strip()[:limit]


def _fact_key(fact):
    parts = [_clean(fact.get(key, "")).casefold()
             for key in ("subject", "predicate", "object")]
    return hashlib.sha256("\0".join(parts).encode("utf-8")).hexdigest()


def validate_fact(fact, allowed_evidence_ids, runtime_evidence_ids):
    """Reject uncited claims and prevent static-only claims becoming verified."""
    subject = _clean(fact.get("subject"))
    predicate = _clean(fact.get("predicate"))
    obj = _clean(fact.get("object"))
    if not (subject and predicate and obj):
        return None
    raw_ids = fact.get("evidence_ids", [])
    if not isinstance(raw_ids, list):
        return None
    evidence_ids = sorted(set(
        value for value in raw_ids
        if isinstance(value, str) and value in allowed_evidence_ids
    ))
    if not evidence_ids:
        return None
    confidence = fact.get("confidence")
    if confidence not in ("verified", "supported", "hypothesis", "unknown"):
        confidence = "hypothesis"
    if confidence == "verified" and not any(
        value in runtime_evidence_ids for value in evidence_ids
    ):
        confidence = "supported"
    return {
        "subject": subject, "predicate": predicate, "object": obj,
        "evidence_ids": evidence_ids, "confidence": confidence,
        "rationale": _clean(fact.get("rationale"), 2000),
    }


def merge_fact_records(existing, incoming):
    """Merge equivalent triples and evidence references into a stable compact set."""
    rank = {"unknown": 0, "hypothesis": 1, "supported": 2, "verified": 3}
    merged = {}
    for fact in list(existing) + list(incoming):
        if not isinstance(fact, dict):
            continue
        key = _fact_key(fact)
        if not all(_clean(fact.get(k)) for k in ("subject", "predicate", "object")):
            continue
        current = merged.get(key)
        if current is None:
            current = {
                "subject": _clean(fact.get("subject")),
                "predicate": _clean(fact.get("predicate")),
                "object": _clean(fact.get("object")),
                "evidence_ids": [], "confidence": "unknown",
                "rationale": _clean(fact.get("rationale"), 2000),
            }
            merged[key] = current
        ids = fact.get("evidence_ids", [])
        if isinstance(ids, list):
            current["evidence_ids"] = sorted(set(
                current["evidence_ids"] + [x for x in ids if isinstance(x, str)]
            ))
        confidence = fact.get("confidence", "hypothesis")
        if confidence not in rank:
            confidence = "hypothesis"
        if rank[confidence] > rank[current["confidence"]]:
            current["confidence"] = confidence
        if not current["rationale"] and _clean(fact.get("rationale")):
            current["rationale"] = _clean(fact.get("rationale"), 2000)
    return [merged[key] for key in sorted(merged)]
