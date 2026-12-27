from __future__ import annotations

import json

from include.wotdata_v2_manager import WOTDataV2Manager
from include.wotdata_v2_scanner import WOTDataV2ScannerWriter


def make_database(path):
    path.mkdir(parents=True, exist_ok=True)
    (path / "manifest.json").write_text(json.dumps({
        "format_version": 2,
        "max_file_size_bytes": 99_000_000,
    }), encoding="utf-8")
    return WOTDataV2Manager(path)


def test_runtime_component_and_native_interface_observations_are_run_scoped(tmp_path):
    database = make_database(tmp_path / "wotdata_v2")
    writer = WOTDataV2ScannerWriter(database)

    cases = (
        ("RuntimeComponentInventory", "component-runtime-page-00000",
         "wot_combined_inventory"),
        ("NativeInterfaceCandidates", "native-interface-reference",
         "native_interface_candidates"),
        ("FailedProbe", "level:lvl2_components", "failed_probe"),
    )

    for record_type, qualified_name, operation in cases:
        first = writer.store_observation(
            "lvl2_components", record_type, qualified_name, operation,
            {"result": "first"}, status="failed" if record_type == "FailedProbe"
            else "inspected", scan_run_id="scanrun:first",
        )
        entity_before = database.get_record(first["entity_id"])

        second = writer.store_observation(
            "lvl2_components", record_type, qualified_name, operation,
            {"result": "second"}, status="failed" if record_type == "FailedProbe"
            else "inspected", scan_run_id="scanrun:second",
        )
        repeated = writer.store_observation(
            "lvl2_components", record_type, qualified_name, operation,
            {"result": "second"}, status="failed" if record_type == "FailedProbe"
            else "inspected", scan_run_id="scanrun:second",
        )

        assert first["entity_id"] == second["entity_id"] == repeated["entity_id"]
        assert first["evidence_id"] != second["evidence_id"]
        assert second["evidence_id"] == repeated["evidence_id"]
        assert database.get_record(first["entity_id"]) == entity_before

    entities = list(database.iter_records("Entity"))
    evidence = list(database.iter_records("Evidence"))
    assert len(entities) == len(cases)
    assert len(evidence) == len(cases) * 2
    assert {item["scan_run_id"] for item in evidence} == {
        "scanrun:first", "scanrun:second"
    }
    database.close()
