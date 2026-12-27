from __future__ import annotations

import json
from datetime import datetime, timezone

import pytest

from include.wotdata_v2_exchange import WOTDataExchangeError, WOTDataV2Exchange
from include.wotdata_v2_manager import WOTDataV2Manager


def make_root(path):
    path.mkdir(parents=True, exist_ok=True)
    (path / "manifest.json").write_text(json.dumps({
        "format_version": 2,
        "max_file_size_bytes": 99_000_000
    }), encoding="utf-8")
    return path


def make_entity(record_id="entity:module:portable", name="portable"):
    now = datetime.now(timezone.utc).isoformat()
    return {
        "schema_version": 1,
        "record_type": "Entity",
        "id": record_id,
        "entity_type": "module",
        "qualified_name": name,
        "level": "lvl4_modules",
        "name": name,
        "parent_id": None,
        "metadata": {},
        "created_at": now,
        "updated_at": now,
    }


def make_evidence():
    return {
        "schema_version": 1,
        "record_type": "Evidence",
        "id": "evidence:portable",
        "entity_id": "entity:module:portable",
        "source": {"kind": "live_repl"},
        "scanner": {"name": "test-scanner", "version": "1"},
        "level": "lvl4_modules",
        "status": "inspected",
        "scan_run_id": None,
        "observed_at": datetime.now(timezone.utc).isoformat(),
        "data": {"confirmed": True},
    }


def test_export_verify_and_import_round_trip(tmp_path):
    source = WOTDataV2Manager(make_root(tmp_path / "source"))
    source.store_entity(make_entity())
    source.store_evidence(make_evidence())
    package = tmp_path / "module-package"

    manifest = WOTDataV2Exchange(source).export_level("lvl4_modules", package)
    assert manifest["record_count"] == 2
    assert all(item["size_bytes"] <= 99_000_000 for item in manifest["files"])

    target = WOTDataV2Manager(make_root(tmp_path / "target"))
    exchange = WOTDataV2Exchange(target)
    assert exchange.verify_package(package)["level"] == "lvl4_modules"
    result = exchange.import_level(package)
    assert result == {
        "level": "lvl4_modules",
        "imported": 2,
        "skipped_identical": 0,
        "total_records": 2,
    }
    assert target.get_record("entity:module:portable") is not None
    assert target.get_record("evidence:portable") is not None


def test_import_is_idempotent_for_identical_ids(tmp_path):
    source = WOTDataV2Manager(make_root(tmp_path / "source"))
    source.store_entity(make_entity())
    package = tmp_path / "package"
    WOTDataV2Exchange(source).export_level("lvl4_modules", package)

    target = WOTDataV2Manager(make_root(tmp_path / "target"))
    exchange = WOTDataV2Exchange(target)
    assert exchange.import_level(package)["imported"] == 1
    result = exchange.import_level(package)
    assert result["imported"] == 0
    assert result["skipped_identical"] == 1


def test_hash_mismatch_is_rejected_before_import(tmp_path):
    source = WOTDataV2Manager(make_root(tmp_path / "source"))
    source.store_entity(make_entity())
    package = tmp_path / "package"
    WOTDataV2Exchange(source).export_level("lvl4_modules", package)
    data_file = next(package.glob("*.jsonl"))
    data_file.write_text(data_file.read_text(encoding="utf-8") + " ", encoding="utf-8")

    target = WOTDataV2Manager(make_root(tmp_path / "target"))
    with pytest.raises(WOTDataExchangeError, match="size mismatch|SHA-256 mismatch"):
        WOTDataV2Exchange(target).import_level(package)
    assert target.get_record("entity:module:portable") is None


def test_conflicting_id_is_rejected_before_any_new_record_is_written(tmp_path):
    source = WOTDataV2Manager(make_root(tmp_path / "source"))
    source.store_entity(make_entity())
    package = tmp_path / "package"
    WOTDataV2Exchange(source).export_level("lvl4_modules", package)

    target = WOTDataV2Manager(make_root(tmp_path / "target"))
    target.store_entity(make_entity(name="different"))
    with pytest.raises(WOTDataExchangeError, match="Import ID conflict"):
        WOTDataV2Exchange(target).import_level(package)
    assert target.get_record("entity:module:portable")["qualified_name"] == "different"


def test_export_refuses_existing_destination_and_unknown_level(tmp_path):
    manager = WOTDataV2Manager(make_root(tmp_path / "source"))
    exchange = WOTDataV2Exchange(manager)
    existing = tmp_path / "existing"
    existing.mkdir()
    with pytest.raises(WOTDataExchangeError, match="already exists"):
        exchange.export_level("lvl4_modules", existing)
    with pytest.raises(WOTDataExchangeError, match="Unknown research level"):
        exchange.export_level("lvl99", tmp_path / "invalid")
