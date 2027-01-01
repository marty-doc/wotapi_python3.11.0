from __future__ import annotations

import json

from include.wotdata_v2_manager import WOTDataV2Manager
from include.wotdata_v2_scanner import WOTDataV2ScannerWriter
from include.wotscaner_manager import WoTScannerManager


def make_root(path):
    path.mkdir(parents=True, exist_ok=True)
    (path / "manifest.json").write_text(json.dumps({
        "format_version": 2,
        "max_file_size_bytes": 99_000_000,
    }), encoding="utf-8")
    return path


class WriterProxy:
    def __init__(self, writer):
        self.writer = writer

    def v2_start_scan_run(self, *args, **kwargs):
        return self.writer.start_run(*args, **kwargs)

    def v2_finish_scan_run(self, *args, **kwargs):
        return self.writer.finish_run(*args, **kwargs)

    def v2_store_observation(self, *args, **kwargs):
        return self.writer.store_observation(*args, **kwargs)

    def v2_read_progress(self):
        return self.writer.read_progress()

    def v2_write_progress(self, value):
        return self.writer.write_progress(value)


class FakeREPL:
    def health(self):
        return {"connected": True}

    def engine_type_probe(self, **kwargs):
        return "engine-types"

    def wot_component_probe(self, **kwargs):
        return "wot-components"

    def run_probe(self, source):
        if source == "engine-types":
            return {
                "ok": False,
                "error": "Type registry temporarily unavailable",
                "traceback": "fake traceback",
            }
        return {"ok": True, "data": {"component_count": 3}}


def test_scanner_persists_success_and_failure_as_v2_evidence_and_marks_partial(tmp_path):
    database = WOTDataV2Manager(make_root(tmp_path / "wotdata_v2"))
    writer = WOTDataV2ScannerWriter(database)
    scanner = WoTScannerManager(
        repl_tools=FakeREPL(),
        data_v2_manager=WriterProxy(writer),
    )
    scanner.level_index = 4
    scanner.level_states = {
        "lvl1_architecture": "COMPLETE",
        "lvl2_components": "COMPLETE",
        "lvl3_packages": "COMPLETE",
        "lvl4_modules": "COMPLETE",
        "lvl5_types": "READY",
        "lvl6_members": "LOCKED",
        "lvl7_objects": "LOCKED",
        "lvl8_implementation": "LOCKED",
    }

    result = scanner.scan_level("lvl5_types")

    assert result["complete"] is False
    assert result["level_status"] == "PARTIAL"
    assert scanner.active_level() == "lvl5_types"
    assert scanner.retry_level() == "lvl5_types"
    assert scanner.level_states["lvl5_types"] == "READY"

    evidence = list(database.iter_records("Evidence"))
    assert len(evidence) == 2
    assert {item["status"] for item in evidence} == {"failed", "inspected"}
    assert all(item["scan_run_id"].startswith("scanrun:") for item in evidence)

    scan_runs = list(database.iter_records("ScanRun"))
    assert {item["status"] for item in scan_runs} == {"running", "partial"}
    assert len(list(database.iter_records("Entity"))) == 2
    database.close()


def test_scanner_restore_keeps_partial_level_active():
    class SavedProgress:
        def read_scan_state(self):
            return {
                "schema_version": 1,
                "levels": {
                    "lvl1_architecture": {"status": "COMPLETE"},
                    "lvl2_components": {"status": "PARTIAL"},
                },
            }

    scanner = WoTScannerManager(data_manager=SavedProgress())
    assert scanner.level_index == 1
    assert scanner.active_level() == "lvl2_components"
    assert scanner.level_states["lvl2_components"] == "PARTIAL"
    assert scanner.status()["state"] == "PARTIAL"
    assert scanner.retry_level() == "lvl2_components"
    assert scanner.level_states["lvl2_components"] == "READY"

def test_v2_tree_queries_return_type_counts_and_bounded_cursors(tmp_path):
    database = WOTDataV2Manager(make_root(tmp_path / "wotdata_v2"))
    writer = WOTDataV2ScannerWriter(database)
    writer.store_observation(
        "lvl4_modules", "Module", "gui", "module_probe",
        {"loaded": True}, scan_run_id="scanrun:test")
    writer.store_observation(
        "lvl4_modules", "Package", "gui.impl", "package_probe",
        {"children": 2}, scan_run_id="scanrun:test")

    counts = writer.group_counts("lvl4_modules")
    assert counts == {"Entity": 2, "Evidence": 2}

    first, cursor = writer.read_page_by_type_cursor(
        "lvl4_modules", "Evidence", None, 1)
    second, next_cursor = writer.read_page_by_type_cursor(
        "lvl4_modules", "Evidence", cursor, 1)
    assert len(first) == 1
    assert len(second) == 1
    assert cursor == 1
    assert next_cursor is None
    database.close()

def test_restart_closes_running_scanrun_as_interrupted_and_restores_partial(tmp_path):
    database = WOTDataV2Manager(make_root(tmp_path / "wotdata_v2"))
    writer = WOTDataV2ScannerWriter(database)
    run = writer.start_run("lvl2_components", {"test": True})
    writer.write_progress({
        "schema_version": 1,
        "active_scan_run_id": run["scan_run_id"],
        "active_scan_level": "lvl2_components",
        "active_scan_started_at": run["started_at"],
        "levels": {
            "lvl1_architecture": {"status": "COMPLETE"},
            "lvl2_components": {"status": "RUNNING"},
        },
    })

    scanner = WoTScannerManager(data_v2_manager=WriterProxy(writer))

    assert scanner.active_level() == "lvl2_components"
    assert scanner.level_states["lvl2_components"] == "PARTIAL"
    assert writer.read_progress().get("active_scan_run_id") is None
    statuses = {record["status"] for record in database.iter_records("ScanRun")}
    assert statuses == {"running", "interrupted"}
    database.close()

def test_lvl2_resume_checkpoints_are_rebuilt_from_latest_v2_evidence(tmp_path):
    database = WOTDataV2Manager(make_root(tmp_path / "wotdata_v2"))
    writer = WOTDataV2ScannerWriter(database)
    writer.store_observation(
        "lvl2_components", "ClassMemberPage",
        "BigWorld-Vehicle-members-0000", "class_member_page",
        {"target": "BigWorld.Vehicle", "next_offset": 200},
        scan_run_id="scanrun:first")
    writer.store_observation(
        "lvl2_components", "GlobalContainerPage",
        "gui-global-items-0000", "global_container_page",
        {"module": "gui", "name": "registry", "next_offset": None},
        scan_run_id="scanrun:first")

    checkpoints = writer.read_resume_checkpoints("lvl2_components")
    class_page = checkpoints["ClassMemberPage"][0]
    global_page = checkpoints["GlobalContainerPage"][0]
    assert class_page["data"]["target"] == "BigWorld.Vehicle"
    assert class_page["data"]["next_offset"] == 200
    assert global_page["data"]["module"] == "gui"
    assert global_page["data"]["next_offset"] is None
    database.close()



def test_filtered_resume_checkpoint_read_loads_only_requested_chunks(tmp_path):
    database = WOTDataV2Manager(make_root(tmp_path / "wotdata_v2"))
    writer = WOTDataV2ScannerWriter(database)
    writer.store_observation(
        "lvl2_components", "ClassMemberPage", "BigWorld.Vehicle-members-0000",
        "class_member_page", {"target": "BigWorld.Vehicle", "members": []},
        scan_run_id="scanrun:filtered")
    writer.store_observation(
        "lvl2_components", "GlobalContainerPage", "gui-registry-items-0000",
        "global_container_page", {"module": "gui", "name": "registry"},
        scan_run_id="scanrun:filtered")
    # Build the sharded cache, then force the filtered reader to use disk.
    writer.read_resume_checkpoints("lvl2_components")
    writer._resume_cache.clear()

    manifest = database.storage.read_json(
        "scan_runs/resume_checkpoints/lvl2_components.json")
    requested = [
        row for row in manifest["chunks"]
        if row["kind"] == "ClassMemberPage"
    ]
    unrelated = [
        row for row in manifest["chunks"]
        if row["kind"] != "ClassMemberPage"
    ]
    original_read_json = database.storage.read_json
    read_paths = []

    def tracked_read_json(path):
        read_paths.append(path)
        return original_read_json(path)

    database.storage.read_json = tracked_read_json
    pages = writer.read_resume_checkpoint_type(
        "lvl2_components", "ClassMemberPage")

    assert len(pages) == 1
    assert pages[0]["qualified_name"] == "BigWorld.Vehicle-members-0000"
    assert all(item["path"] in read_paths for item in requested)
    assert all(item["path"] not in read_paths for item in unrelated)
    database.close()


def test_lvl2_can_reuse_loaded_module_inventory_from_level1(tmp_path):
    database = WOTDataV2Manager(make_root(tmp_path / "wotdata_v2"))
    writer = WOTDataV2ScannerWriter(database)
    writer.store_observation(
        "lvl1_architecture", "LoadedModulePage",
        "loaded-modules-page-0000", "loaded_modules",
        {
            "page_index": 0,
            "items": [
                {"name": "BigWorld", "file": None},
                {"name": "ResMgr", "file": None},
            ],
            "next_offset": None,
        },
        scan_run_id="scanrun:level1")
    checkpoints = writer.read_resume_checkpoints("lvl1_architecture")
    pages = checkpoints["LoadedModulePage"]
    assert len(pages) == 1
    assert [item["name"] for item in pages[0]["data"]["items"]] == [
        "BigWorld", "ResMgr"
    ]
    database.close()


def test_v2_observations_reuse_stable_entity_and_append_run_scoped_evidence(tmp_path):
    database = WOTDataV2Manager(make_root(tmp_path / "wotdata_v2"))
    writer = WOTDataV2ScannerWriter(database)

    first = writer.store_observation(
        "lvl2_components", "RuntimeComponentInventory",
        "component-runtime-page-00000", "wot_combined_inventory",
        {"page_index": 0, "modules": [{"module": "gui"}]},
        scan_run_id="scanrun:first")
    entity_before = database.get_record(first["entity_id"])

    second = writer.store_observation(
        "lvl2_components", "RuntimeComponentInventory",
        "component-runtime-page-00000", "wot_combined_inventory",
        {"page_index": 0, "modules": [{"module": "gui", "globals": []}]},
        scan_run_id="scanrun:second")

    # Re-emitting an identical event in the same run is also idempotent.
    repeated = writer.store_observation(
        "lvl2_components", "RuntimeComponentInventory",
        "component-runtime-page-00000", "wot_combined_inventory",
        {"page_index": 0, "modules": [{"module": "gui", "globals": []}]},
        scan_run_id="scanrun:second")

    entity_after = database.get_record(first["entity_id"])
    assert first["entity_id"] == second["entity_id"]
    assert first["entity_id"] == repeated["entity_id"]
    assert first["evidence_id"] != second["evidence_id"]
    assert second["evidence_id"] == repeated["evidence_id"]
    assert entity_after == entity_before
    assert len(list(database.iter_records("Entity"))) == 1
    evidence = list(database.iter_records("Evidence"))
    assert len(evidence) == 2
    assert {item["scan_run_id"] for item in evidence} == {
        "scanrun:first", "scanrun:second"
    }
    database.close()




def test_refreshing_completed_level_reopens_downstream_frontier():
    scanner = WoTScannerManager(repl_tools=FakeREPL())
    scanner.level_index = 8
    scanner.level_states = {level: "COMPLETE" for level in (
        "lvl1_architecture", "lvl2_components", "lvl3_packages",
        "lvl4_modules", "lvl5_types", "lvl6_members",
        "lvl7_objects", "lvl8_implementation",
    )}

    next_level = scanner._set_refresh_frontier("lvl3_packages", completed=True)

    assert next_level == "lvl4_modules"
    assert scanner.level_index == 3
    assert scanner.level_states["lvl3_packages"] == "COMPLETE"
    assert scanner.level_states["lvl4_modules"] == "READY"
    assert scanner.level_states["lvl5_types"] == "LOCKED"


def test_progress_persists_downstream_invalidation(tmp_path):
    database = WOTDataV2Manager(make_root(tmp_path / "wotdata_v2"))
    writer = WOTDataV2ScannerWriter(database)
    scanner = WoTScannerManager(
        repl_tools=FakeREPL(), data_v2_manager=WriterProxy(writer))
    scanner.level_index = 3
    scanner.level_states = {
        "lvl1_architecture": "COMPLETE",
        "lvl2_components": "COMPLETE",
        "lvl3_packages": "COMPLETE",
        "lvl4_modules": "READY",
        "lvl5_types": "LOCKED",
        "lvl6_members": "LOCKED",
        "lvl7_objects": "LOCKED",
        "lvl8_implementation": "LOCKED",
    }

    scanner._persist_progress("lvl3_packages", "COMPLETE")
    saved = writer.read_progress()
    assert saved["levels"]["lvl3_packages"]["status"] == "COMPLETE"
    assert saved["levels"]["lvl4_modules"]["status"] == "READY"
    assert saved["levels"]["lvl5_types"]["status"] == "LOCKED"
    database.close()


def test_noop_continue_preserves_existing_level_record_count(tmp_path):
    database = WOTDataV2Manager(make_root(tmp_path / "wotdata_v2"))
    writer = WOTDataV2ScannerWriter(database)
    writer.write_progress({
        "schema_version": 1,
        "levels": {
            "lvl1_architecture": {"status": "COMPLETE", "records": 7},
            "lvl2_components": {"status": "COMPLETE", "records": 12},
            "lvl3_packages": {"status": "COMPLETE", "records": 7},
            "lvl4_modules": {"status": "COMPLETE", "records": 7},
            "lvl5_types": {"status": "PARTIAL", "records": 144},
        },
    })
    scanner = WoTScannerManager(
        repl_tools=FakeREPL(),
        data_v2_manager=WriterProxy(writer),
    )

    scanner._persist_progress(
        "lvl5_types", "PARTIAL", records=0,
        error="Level is partial: 48 failed probes",
    )

    assert writer.read_progress()["levels"]["lvl5_types"]["records"] == 144
    database.close()
