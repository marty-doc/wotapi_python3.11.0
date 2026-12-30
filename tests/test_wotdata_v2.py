from __future__ import annotations

import json
from datetime import datetime, timezone

import pytest

from include.wotdata_v2_manager import WOTDataV2Manager
from include.wotdata_v2_scanner import WOTDataV2ScannerWriter
from include.wotdata_v2_storage import WOTDataStorage, WOTDataStorageError
from include.wotdata_v2_validator import WOTDataValidationError


def make_root(tmp_path):
    (tmp_path / "manifest.json").write_text(json.dumps({
        "format_version": 2,
        "max_file_size_bytes": 99_000_000
    }), encoding="utf-8")
    return tmp_path


def entity(record_id="entity:module:sample", name="sample", padding=""):
    now = datetime.now(timezone.utc).isoformat()
    return {
        "schema_version": 1,
        "record_type": "Entity",
        "id": record_id,
        "entity_type": "module",
        "qualified_name": name,
        "level": "lvl4_modules",
        "name": name.rsplit(".", 1)[-1],
        "parent_id": None,
        "metadata": {"padding": padding},
        "created_at": now,
        "updated_at": now,
    }


def evidence(record_id="evidence:one", entity_id="entity:module:sample"):
    return {
        "schema_version": 1,
        "record_type": "Evidence",
        "id": record_id,
        "entity_id": entity_id,
        "source": {"kind": "live_repl"},
        "scanner": {"name": "test", "version": "1"},
        "level": "lvl4_modules",
        "status": "inspected",
        "scan_run_id": None,
        "observed_at": datetime.now(timezone.utc).isoformat(),
        "data": {"loaded": True},
    }



def test_iter_level_records_reads_only_requested_level(tmp_path):
    manager = WOTDataV2Manager(make_root(tmp_path))
    level4 = entity()
    level5 = entity("entity:module:level5", "level5.module")
    level5["level"] = "lvl5_types"
    manager.store_entity(level4)
    manager.store_entity(level5)

    assert [row["id"] for row in manager.iter_level_records("lvl5_types", "Entity")] == [
        "entity:module:level5"
    ]
    manager.close()


def test_resume_checkpoints_keep_evidence_status_and_scope_level(tmp_path):
    manager = WOTDataV2Manager(make_root(tmp_path))
    level5 = entity("entity:type:engine", "engine-types")
    level5["level"] = "lvl5_types"
    level5["metadata"] = {"observation_type": "TypeInventory"}
    manager.store_entity(level5)

    failed = evidence("evidence:failed-engine", level5["id"])
    failed["level"] = "lvl5_types"
    failed["status"] = "failed"
    failed["data"] = {"probe_ok": False}
    manager.store_evidence(failed)

    unrelated = entity("entity:module:other", "other.module")
    manager.store_entity(unrelated)
    writer = WOTDataV2ScannerWriter(manager)
    checkpoints = writer.read_resume_checkpoints("lvl5_types")

    assert checkpoints["TypeInventory"][0]["qualified_name"] == "engine-types"
    assert checkpoints["TypeInventory"][0]["status"] == "failed"
    manager.close()


def test_resume_checkpoints_use_persistent_sharded_cache(tmp_path):
    manager = WOTDataV2Manager(make_root(tmp_path))
    for number in range(2):
        level5 = entity("entity:type:cached:%s" % number, "cached-type-%s" % number)
        level5["level"] = "lvl5_types"
        level5["metadata"] = {"observation_type": "TypeInventory"}
        manager.store_entity(level5)

        saved = evidence("evidence:cached:%s" % number, level5["id"])
        saved["level"] = "lvl5_types"
        saved["data"] = {"type_name": "CachedType%s" % number}
        manager.store_evidence(saved)

    first = WOTDataV2ScannerWriter(manager)
    first.CHECKPOINT_CACHE_CHUNK_BYTES = 1
    result = first.read_resume_checkpoints("lvl5_types")
    assert len(result["TypeInventory"]) == 2
    cache_path = tmp_path / "scan_runs/resume_checkpoints/lvl5_types.json"
    manifest = json.loads(cache_path.read_text(encoding="utf-8"))
    assert manifest["schema_version"] == 2
    assert len(manifest["chunks"]) == 2
    assert all((tmp_path / item["path"]).is_file() for item in manifest["chunks"])

    def unexpected_scan(*args, **kwargs):
        raise AssertionError("persistent checkpoint cache should avoid shard scans")

    manager.iter_level_records = unexpected_scan
    second = WOTDataV2ScannerWriter(manager)
    cached = second.read_resume_checkpoints("lvl5_types")
    assert {row["qualified_name"] for row in cached["TypeInventory"]} == {
        "cached-type-0", "cached-type-1"
    }
    manager.close()


def test_store_read_and_duplicate_idempotency(tmp_path):
    manager = WOTDataV2Manager(make_root(tmp_path))
    record = entity()
    location = manager.store_entity(record)
    assert manager.store_entity(record) == location
    assert manager.get_record(record["id"]) == record
    with pytest.raises(WOTDataValidationError):
        manager.store_entity(entity(padding="different"))
    assert len(list(manager.iter_records("Entity"))) == 1


def test_jsonl_rotation_never_splits_records(tmp_path):
    manager = WOTDataV2Manager(make_root(tmp_path), max_file_size=800)
    for number in range(5):
        manager.store_entity(entity(
            f"entity:module:m{number}", f"module_{number}", "x" * 220
        ))
    shards = sorted((tmp_path / "data/lvl4_modules/entities").glob("*.jsonl"))
    assert len(shards) >= 2
    assert all(path.stat().st_size <= 800 for path in shards)
    assert sum(1 for path in shards for line in path.read_text(encoding="utf-8").splitlines()
               if json.loads(line)) == 5
    manager.close()
    index_files = list((tmp_path / "indexes").glob("*.json"))
    assert index_files
    assert all(path.stat().st_size <= 800 for path in index_files)


def test_indexes_save_load_and_rebuild(tmp_path):
    manager = WOTDataV2Manager(make_root(tmp_path))
    manager.store_entity(entity())
    manager.store_evidence(evidence())
    manager.save_indexes()

    restored = WOTDataV2Manager(tmp_path, auto_rebuild_index=False)
    assert restored.index.load() == 2
    assert restored.get_record("entity:module:sample") is not None
    assert restored.find_by_name("sample")[0]["id"] == "entity:module:sample"
    assert restored.find_evidence("entity:module:sample")[0]["id"] == "evidence:one"

    rebuilt = WOTDataV2Manager(tmp_path)
    assert rebuilt.rebuild_indexes() == 2
    assert rebuilt.get_record("evidence:one")["entity_id"] == "entity:module:sample"


def test_rejects_invalid_record_and_path_escape(tmp_path):
    manager = WOTDataV2Manager(make_root(tmp_path))
    bad = entity()
    bad["level"] = "lvl99"
    with pytest.raises(WOTDataValidationError):
        manager.store_entity(bad)
    storage = WOTDataStorage(tmp_path)
    with pytest.raises(WOTDataStorageError):
        storage.resolve("../outside.json")


def test_rejects_single_record_larger_than_shard_limit(tmp_path):
    manager = WOTDataV2Manager(make_root(tmp_path), max_file_size=256)
    with pytest.raises(WOTDataStorageError):
        manager.store_entity(entity(padding="z" * 1000))


def test_file_integrity_report_and_index_checkpoint(tmp_path):
    manager = WOTDataV2Manager(make_root(tmp_path))
    manager.store_entity(entity())
    manager.close()
    report = manager.validate_files()
    assert report["valid"] is True
    assert report["oversized"] == []
    assert (tmp_path / "indexes/manifest.json").is_file()



def test_stale_index_is_rebuilt_after_unsaved_primary_append(tmp_path):
    manager = WOTDataV2Manager(make_root(tmp_path))
    manager.store_entity(entity())
    manager.save_indexes()

    # Simulate a process ending after a primary append but before index checkpoint.
    manager.storage.append_jsonl(
        "data/lvl4_modules/entities", "entities",
        entity("entity:module:late", "late")
    )
    reopened = WOTDataV2Manager(tmp_path)
    assert reopened.get_record("entity:module:late") is not None
    assert len(reopened.find_by_type("module")) == 2
