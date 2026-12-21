import json
import tempfile
import threading
import unittest
from pathlib import Path

from ai_assistant.research_loop import BATCH_MARKER
from ai_assistant.safety import get_scan_template
from ai_assistant.scanner import ScanCoordinator


class FakeRepl:
    def __init__(self):
        self.sources = []

    def test_connection(self):
        return "WOT_REPL_CONNECTION_OK"

    def request(self, source):
        self.sources.append(source)
        if source == get_scan_template("lvl4_python_client"):
            return repr({"builtin_module_names": ["BigWorld", "Math"],
                         "loaded_module_names": ["BigWorld", "gui.mods", "sample"]})
        if "_wot_names=" in source:
            start = source.split("_wot_names=", 1)[1].split(";", 1)[0]
            names = json.loads(start)
            return BATCH_MARKER + json.dumps([
                {"module": name, "status": "ok", "count": 1, "symbols": ["ready"]}
                for name in names
            ])
        return "baseline-ok"


class FakeStore:
    def __init__(self):
        self.rows = []

    def add(self, *args):
        self.rows.append(args)


class FakeOllama:
    def __init__(self):
        self.chat_calls = 0

    def tags(self):
        return {"models": [{"name": "qwen2.5-coder:3b"}]}

    def chat(self, model, system, prompt, format=None):
        self.chat_calls += 1
        candidates = json.loads(prompt.split("\n", 1)[1])
        return json.dumps({"modules": candidates[:2]})


class BrokenOllama:
    def tags(self):
        raise RuntimeError("offline")


class FullScanTests(unittest.TestCase):
    def test_lvl2_returns_compact_summary_not_raw_native_dump(self):
        class NativeRepl(FakeRepl):
            def request(self, source):
                self.sources.append(source)
                if source == get_scan_template("lvl2_native_engine"):
                    payload = [{
                        "module": "BigWorld",
                        "loaded": True,
                        "symbols": [{"name": "Vehicle", "kind": "pybind11_type",
                                     "callable": True, "members": ["position"]}],
                    }]
                    return "WOT_NATIVE_JSON:" + json.dumps(payload)
                return super().request(source)

        repl, store = NativeRepl(), FakeStore()
        scanner = ScanCoordinator(repl, store, lambda _message: None)
        result = scanner.scan_level("lvl2_native_engine")
        self.assertIn("evidence saved", result)
        self.assertIn("structured_modules=1", result)
        self.assertNotIn("WOT_NATIVE_JSON", result)
        self.assertLess(len(result), 300)
        self.assertTrue(store.rows)

    def test_connection_validates_real_batch_contract(self):
        repl, store = FakeRepl(), FakeStore()
        message = ScanCoordinator(repl, store, lambda _message: None).test_connection()
        self.assertIn("batch JSON", message)
        self.assertEqual(len(store.rows), 1)
        self.assertIn("_wot_names=", repl.sources[0])

    def test_controlled_imports_have_a_hard_per_scan_ceiling_and_zero_disables(self):
        from ai_assistant.scanner import MAX_CONTROLLED_IMPORTS_PER_FULL_SCAN

        repl, store = FakeRepl(), FakeStore()
        scanner = ScanCoordinator(repl, store, lambda _message: None)
        disabled = scanner._run_controlled_imports(
            ["candidate_%02d" % n for n in range(20)], 0, None
        )
        self.assertEqual(disabled["attempted"], 0)
        self.assertEqual(repl.sources, [])

        bounded = scanner._run_controlled_imports(
            ["candidate_%02d" % n for n in range(20)], 1000, None
        )
        self.assertEqual(bounded["attempted"], MAX_CONTROLLED_IMPORTS_PER_FULL_SCAN)
        self.assertEqual(len(repl.sources), MAX_CONTROLLED_IMPORTS_PER_FULL_SCAN)

    def test_full_scan_runs_five_levels_and_inspects_selected_modules(self):
        repl, store, messages = FakeRepl(), FakeStore(), []
        scanner = ScanCoordinator(repl, store, messages.append)
        planner = FakeOllama()
        result = scanner.full_scan(planner, "qwen2.5-coder:3b")
        self.assertEqual(result["status"], "complete")
        self.assertEqual(result["builtin_modules_total"], 2)
        self.assertEqual(result["loaded_modules_total"], 3)
        self.assertEqual(result["builtin_loaded_overlap"], 1)
        inventories = [row for row in store.rows
                       if row[2] in ("sys.builtin_module_names", "sys.modules",
                                     "builtin-sys.modules-overlap")]
        self.assertEqual(len(inventories), 3)
        inventory_payloads = [json.loads(row[3]) for row in inventories]
        self.assertEqual({row["source"] for row in inventory_payloads},
                         {"sys.builtin_module_names", "sys.modules",
                          "intersection(sys.builtin_module_names, sys.modules)"})
        self.assertEqual(result["modules_discovered"], 3)
        self.assertEqual(result["modules_inspected"], 3)
        self.assertEqual(result["module_batches"], 1)
        self.assertEqual(planner.chat_calls, 0)
        self.assertTrue(any("Ollama planner disabled" in message for message in messages))
        self.assertEqual(len(repl.sources), 6)
        self.assertEqual(len(store.rows), 13)  # includes three separate module inventory records

    def test_full_scan_reports_progress_for_each_research_level(self):
        events = []
        scanner = ScanCoordinator(FakeRepl(), FakeStore(), lambda _message: None)
        scanner.set_level_callback(
            lambda level, state, running: events.append((level, state, running))
        )

        result = scanner.full_scan(None, "qwen2.5-coder:3b")

        self.assertEqual(result["status"], "complete")
        self.assertEqual(
            [level for level, state, running in events if running],
            ["lvl1_executable", "lvl2_native_engine", "lvl3_python_runtime",
             "lvl4_python_client", "lvl5_data_resources"],
        )
        self.assertEqual(
            [level for level, state, running in events if not running],
            ["lvl1_executable", "lvl2_native_engine", "lvl3_python_runtime",
             "lvl4_python_client", "lvl5_data_resources"],
        )

    def test_static_catalog_is_used_as_hint_but_never_saved_as_evidence(self):
        class Catalog:
            available = True
            modules = {
                "BigWorld": {
                    "imports": [], "imported_by_count": 50,
                    "symbols": [{"kind": "class", "name": "BigWorld"}],
                    "contract_metadata": {
                        "schemas": [{"name": "Schema"}],
                        "enums": [{"name": "State"}],
                    },
                },
            }

            def summary(self):
                return {"module_count": 1, "symbol_count": 1,
                        "schema_count": 1, "enum_count": 1,
                        "descriptor_count": 0}

            def planner_context(self, names):
                return [{"module": name, "static_hint": True} for name in names]

        store = FakeStore()
        messages = []
        result = ScanCoordinator(
            FakeRepl(), store, messages.append, catalog=Catalog()
        ).full_scan(None, "qwen2.5-coder:3b")
        self.assertEqual(result["status"], "complete")
        sources = [row[2] for row in store.rows]
        self.assertNotIn("static-client-reference-catalog", sources)
        self.assertFalse(any(source.startswith("catalog-context:") for source in sources))
        self.assertTrue(any("not written to wotdata" in message for message in messages))

    def test_full_scan_falls_back_when_ollama_is_offline(self):
        repl, store = FakeRepl(), FakeStore()
        result = ScanCoordinator(repl, store, lambda _message: None).full_scan(
            BrokenOllama(), "qwen2.5-coder:3b"
        )
        self.assertEqual(result["status"], "complete")
        self.assertEqual(result["modules_inspected"], 3)
        self.assertEqual(result["module_batches"], 1)

    def test_missing_batch_rows_remain_pending_for_next_scan(self):
        class PersistentStore(FakeStore):
            def __init__(self, root):
                super().__init__()
                self.root = Path(root)

        class PartialRepl(FakeRepl):
            def __init__(self):
                super().__init__()
                self.partial = True

            def request(self, source):
                if "_wot_names=" in source and self.partial:
                    self.partial = False
                    start = source.split("_wot_names=", 1)[1].split(";", 1)[0]
                    names = json.loads(start)
                    return BATCH_MARKER + json.dumps([
                        {"module": names[0], "status": "ok", "count": 1,
                         "symbols": ["ready"]}
                    ])
                return super().request(source)

        with tempfile.TemporaryDirectory() as root:
            repl = PartialRepl()
            store = PersistentStore(root)
            scanner = ScanCoordinator(repl, store, lambda _message: None)
            first = scanner.full_scan(FakeOllama(), "qwen2.5-coder:3b")
            # Missing rows are retried immediately in smaller batches; a
            # transient partial response no longer forces another button press.
            self.assertEqual(first["status"], "complete")
            self.assertEqual(first["uninspected_modules"], 0)
            self.assertEqual(first["modules_inspected"], 3)



    def test_full_scan_isolates_one_bad_extension_module_and_continues(self):
        class DescriptorFailureRepl(FakeRepl):
            def request(self, source):
                self.sources.append(source)
                if source == get_scan_template("lvl4_python_client"):
                    return repr({"builtin_module_names": ["BigWorld"],
                                 "loaded_module_names": ["BigWorld", "badmodule", "sample"]})
                if "_wot_names=" in source:
                    start = source.split("_wot_names=", 1)[1].split(";", 1)[0]
                    names = json.loads(start)
                    if "badmodule" in names and "_wot_shallow=True" not in source:
                        raise RuntimeError("TypeError: member_descriptor has no __getitem__")
                    return BATCH_MARKER + json.dumps([
                        {"module": name, "status": "ok", "count": 1,
                         "symbols": ["ready"], "details": []}
                        for name in names
                    ])
                return "baseline-ok"

        repl, store = DescriptorFailureRepl(), FakeStore()
        result = ScanCoordinator(repl, store, lambda _message: None).full_scan(
            None, "qwen2.5-coder:3b"
        )
        self.assertEqual(result["status"], "complete")
        self.assertEqual(result["modules_inspected"], 3)
        self.assertEqual(result["modules_unavailable"], 0)
        self.assertFalse(result["errors"])
        evidence = [row for row in store.rows if row[2] == "module-inspection:badmodule"]
        self.assertEqual(len(evidence), 1)
        self.assertIn("inspection_depth': 'shallow'", evidence[0][3])
        self.assertIn("member_descriptor", evidence[0][3])

    def test_python_wrapper_source_resolution_is_hint_not_knowledge_evidence(self):
        class Resolver:
            def resolve(self, filename, symbol, line_hint):
                return {"status": "matched", "runtime_filename": filename,
                        "symbol": symbol, "line_hint": line_hint,
                        "path": "reference/scripts/common/bwdeprecations.py",
                        "definition_found": True,
                        "definition_source": "def stime():\\n    return 0"}

        store = FakeStore()
        messages = []
        scanner = ScanCoordinator(
            FakeRepl(), store, messages.append, source_resolver=Resolver(),
        )
        scanner._save_python_source_evidence({
            "module": "BigWorld",
            "details": [{
                "name": "stime", "kind": "function",
                "filename": "scripts/common/bwdeprecations.py",
                "firstlineno": 22,
            }],
        })
        self.assertEqual(store.rows, [])
        self.assertTrue(any("not added to wotdata" in message for message in messages))


    def test_empty_repl_output_is_not_saved_as_evidence(self):
        class EmptyRepl(FakeRepl):
            def request(self, source):
                if source == get_scan_template("lvl1_executable"):
                    return "OK\n"
                return super().request(source)

        store = FakeStore()
        scanner = ScanCoordinator(EmptyRepl(), store, lambda _message: None)
        with self.assertRaises(RuntimeError):
            scanner.scan_level("lvl1_executable")
        self.assertEqual(store.rows, [])

    def test_full_scan_persists_separate_builtin_loaded_and_overlap_inventories(self):
        class InventoryRepl(FakeRepl):
            def request(self, source):
                if source == get_scan_template("lvl3_python_runtime"):
                    return repr({"builtin_names": ["BigWorld", "Math", "sys"]})
                if source == get_scan_template("lvl4_python_client"):
                    return repr({"loaded_module_names": ["BigWorld", "gui.mods", "sys"]})
                return super().request(source)

        store = FakeStore()
        result = ScanCoordinator(InventoryRepl(), store, lambda _message: None).full_scan(
            None, "qwen2.5-coder:3b"
        )
        self.assertEqual(result["builtin_modules_total"], 3)
        self.assertEqual(result["sys_modules_total"], 3)
        self.assertEqual(result["builtin_loaded_overlap"], 2)
        sources = dict((row[2], row[3]) for row in store.rows)
        self.assertEqual(json.loads(sources["sys.builtin_module_names"])["modules"],
                         ["BigWorld", "Math", "sys"])
        self.assertEqual(json.loads(sources["sys.modules"])["modules"],
                         ["BigWorld", "gui.mods", "sys"])
        self.assertEqual(json.loads(sources["builtin-sys.modules-overlap"])["modules"],
                         ["BigWorld", "sys"])



    def test_unavailable_modules_are_retried_on_the_next_scan(self):
        from ai_assistant.scan_state import load_or_create_state, save_state

        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "full_scan_state.json"
            names = ["good_module", "temporarily_broken"]
            save_state(path, {
                "inventory_fingerprint": "old",
                "pending": [],
                "inspected": ["good_module"],
                "unavailable": ["temporarily_broken"],
                "completed": True,
            })
            state = load_or_create_state(path, names)
            self.assertEqual(state["pending"], ["temporarily_broken"])
            self.assertEqual(state["inspected"], ["good_module"])
            self.assertEqual(state["unavailable"], ["temporarily_broken"])
            self.assertFalse(state["completed"])

    def test_not_loaded_modules_are_dormant_until_inventory_changes(self):
        from ai_assistant.scan_state import inventory_fingerprint, load_or_create_state, save_state

        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "full_scan_state.json"
            names = ["loaded_module", "late_module"]
            save_state(path, {
                "inventory_fingerprint": inventory_fingerprint(names),
                "pending": [],
                "inspected": ["loaded_module"],
                "unavailable": [],
                "not_loaded": ["late_module"],
                "completed": False,
            })
            same = load_or_create_state(path, names)
            self.assertEqual(same["pending"], [])
            self.assertEqual(same["not_loaded"], ["late_module"])
            changed = load_or_create_state(path, names + ["new_module"])
            self.assertEqual(changed["pending"], ["late_module", "new_module"])
            self.assertEqual(changed["not_loaded"], [])

    def test_full_scan_does_not_repeat_not_loaded_repl_work_on_next_click(self):
        class PersistentStore(FakeStore):
            def __init__(self, root):
                super().__init__()
                self.root = Path(root)

        class NotLoadedRepl(FakeRepl):
            def request(self, source):
                self.sources.append(source)
                if source == get_scan_template("lvl4_python_client"):
                    return repr({"builtin_module_names": [],
                                 "loaded_module_names": ["late_module"]})
                if "_wot_names=" in source:
                    return BATCH_MARKER + json.dumps([
                        {"module": "late_module", "status": "not_loaded",
                         "count": 0, "symbols": [], "details": []}
                    ])
                return super().request(source)

        with tempfile.TemporaryDirectory() as root:
            repl = NotLoadedRepl()
            store = PersistentStore(root)
            scanner = ScanCoordinator(repl, store, lambda _message: None)
            first = scanner.full_scan(None, "qwen2.5-coder:3b")
            self.assertEqual(first["status"], "partial")
            self.assertEqual(first["modules_not_loaded"], 1)
            requests_after_first = len([s for s in repl.sources if "_wot_names=" in s])
            second = scanner.full_scan(None, "qwen2.5-coder:3b")
            requests_after_second = len([s for s in repl.sources if "_wot_names=" in s])
            self.assertEqual(requests_after_first, 1)
            self.assertEqual(requests_after_second, 1)
            self.assertEqual(second["modules_not_loaded"], 1)
            self.assertEqual(second["modules_scheduled"], 0)

    def test_legacy_not_loaded_failures_migrate_without_requeue(self):
        from ai_assistant.scan_state import inventory_fingerprint, load_or_create_state, save_state

        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "full_scan_state.json"
            names = ["stable_module", "not_loaded_module"]
            save_state(path, {
                "inventory_fingerprint": inventory_fingerprint(names),
                "pending": [],
                "inspected": ["stable_module"],
                "unavailable": ["not_loaded_module"],
                "failure_details": {
                    "not_loaded_module": {
                        "failure_kind": "not_loaded_at_inspection",
                        "error": "REPL inspection status: not_loaded",
                    }
                },
                "completed": False,
            })
            state = load_or_create_state(path, names)
            self.assertEqual(state["pending"], [])
            self.assertEqual(state["unavailable"], [])
            self.assertEqual(state["not_loaded"], ["not_loaded_module"])
            self.assertEqual(state["failure_details"], {})

    def test_successful_retry_clears_previous_unavailable_state(self):
        class RetryRepl(FakeRepl):
            def request(self, source):
                if source == get_scan_template("lvl4_python_client"):
                    return repr({"builtin_module_names": [],
                                 "loaded_module_names": ["temporarily_broken"]})
                return super().request(source)

        from ai_assistant.scan_state import save_state
        with tempfile.TemporaryDirectory() as root:
            store = FakeStore()
            store.root = Path(root)
            state_path = Path(root) / "_index" / "full_scan_state.json"
            state_path.parent.mkdir(parents=True)
            save_state(state_path, {
                "inventory_fingerprint": "old",
                "pending": [],
                "inspected": [],
                "unavailable": ["temporarily_broken"],
                "completed": False,
            })
            result = ScanCoordinator(
                RetryRepl(), store, lambda _message: None
            ).full_scan(None, "qwen2.5-coder:3b")
            self.assertEqual(result["modules_inspected"], 1)
            self.assertEqual(result["modules_unavailable"], 0)
            saved = json.loads(state_path.read_text(encoding="utf-8"))
            self.assertEqual(saved["unavailable"], [])
            self.assertTrue(saved["completed"])

    def test_full_scan_drains_more_than_old_per_click_limit(self):
        names = ["module_%04d" % index for index in range(1005)]

        class LargeInventoryRepl(FakeRepl):
            def request(self, source):
                if source == get_scan_template("lvl4_python_client"):
                    return repr({"builtin_module_names": [],
                                 "loaded_module_names": names})
                return super().request(source)

        result = ScanCoordinator(
            LargeInventoryRepl(), FakeStore(), lambda _message: None
        ).full_scan(None, "qwen2.5-coder:3b", max_passes=1)
        self.assertEqual(result["status"], "complete")
        self.assertEqual(result["modules_inspected"], len(names))
        self.assertEqual(result["uninspected_modules"], 0)

    def test_stop_scan_finishes_current_batch_and_keeps_checkpoint(self):
        event = threading.Event()

        class StopAfterFirstBatchRepl(FakeRepl):
            def request(self, source):
                if source == get_scan_template("lvl4_python_client"):
                    return repr({"builtin_module_names": [],
                                 "loaded_module_names": ["module_%02d" % n for n in range(20)]})

                response = super().request(source)
                if "_wot_names=" in source:
                    event.set()
                return response

        scanner = ScanCoordinator(
            StopAfterFirstBatchRepl(), FakeStore(), lambda _message: None
        )
        scanner.set_cancel_event(event)
        result = scanner.full_scan(None, "qwen2.5-coder:3b")
        self.assertEqual(result["status"], "stopped")
        self.assertEqual(result["modules_inspected"], 8)
        self.assertEqual(result["uninspected_modules"], 12)
        self.assertIsNotNone(scanner._memory_checkpoint)



class FailureDiagnosticsTests(unittest.TestCase):
    def test_failure_details_are_classified_and_attempt_count_increments(self):
        from ai_assistant.scan_state import record_failure

        state = {"failure_details": {}}
        record_failure(
            state, "BigWorld",
            "TypeError: member_descriptor has no attribute __getitem__",
            inspection_depth="shallow",
        )
        record_failure(state, "BigWorld", "REPL request timed out")
        detail = state["failure_details"]["BigWorld"]
        self.assertEqual(detail["failure_kind"], "timeout")
        self.assertEqual(detail["attempt_count"], 2)
        self.assertEqual(detail["inspection_depth"], "deep")
        self.assertTrue(detail["last_attempt_at"])
        self.assertLessEqual(len(detail["error"]), 2000)

    def test_non_module_binding_has_a_distinct_failure_category(self):
        from ai_assistant.scan_state import classify_failure

        self.assertEqual(
            classify_failure("REPL inspection status: non_module"),
            "non_module_binding",
        )

    def test_not_loaded_status_is_not_misclassified_as_repl_transport_failure(self):
        from ai_assistant.scan_state import classify_failure, record_failure, summarize_failures

        self.assertEqual(
            classify_failure("REPL inspection status: not_loaded"),
            "not_loaded_at_inspection",
        )
        state = {"failure_details": {}}
        record_failure(state, "gui.mods", "REPL inspection status: not_loaded")
        record_failure(state, "gui.battle", "REPL inspection status: not_loaded")
        summary = summarize_failures(state, sample_limit=1)
        self.assertEqual(summary["by_kind"], {"not_loaded_at_inspection": 2})
        self.assertEqual(len(summary["samples"]["not_loaded_at_inspection"]), 1)

    def test_failure_details_survive_inventory_reconciliation_only_for_unavailable(self):
        from ai_assistant.scan_state import load_or_create_state, save_state

        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "full_scan_state.json"
            save_state(path, {
                "inventory_fingerprint": "old",
                "pending": [],
                "inspected": ["healthy"],
                "unavailable": ["broken"],
                "failure_details": {
                    "broken": {"error": "descriptor failed", "failure_kind": "descriptor_introspection"},
                    "removed": {"error": "stale"},
                },
                "completed": False,
            })
            state = load_or_create_state(path, ["healthy", "broken", "new"])
            self.assertEqual(set(state["failure_details"]), {"broken"})
            self.assertEqual(state["failure_details"]["broken"]["failure_kind"],
                             "descriptor_introspection")
            self.assertEqual(state["pending"], ["broken", "new"])

    def test_successful_inspection_clears_failure_details(self):
        from ai_assistant.scan_state import clear_failure

        state = {"failure_details": {"sample": {"error": "previous error"}}}
        clear_failure(state, "sample")
        self.assertEqual(state["failure_details"], {})



    def test_batch_source_guards_non_mapping_dunder_dict_descriptors(self):
        from ai_assistant.research_loop import build_batch_source

        source = build_batch_source(["sample"])
        self.assertIn("_wot_dict=lambda o:", source)
        self.assertIn("hasattr(d,'keys') and hasattr(d,'get')", source)
        self.assertIn("(_wot_dict(m)).keys()", source)
        self.assertIn("(_wot_dict(v)).keys()", source)
        self.assertNotIn("getattr(m,'__dict__',{}) or {}", source)
        self.assertNotIn("getattr(v,'__dict__',{}) or {}", source)

    def test_lvl5_runs_bounded_vfs_only_after_passive_resmgr_confirmation(self):
        class VFSRepl:
            def __init__(self):
                self.sources = []

            def request(self, source):
                self.sources.append(source)
                return json.dumps({"directory": "", "entries": [], "error": "",
                                   "truncated": False})

        repl, store = VFSRepl(), FakeStore()
        scanner = ScanCoordinator(repl, store, lambda _message: None)
        skipped = scanner._run_vfs_inventory_if_available("not-a-python-dict")
        self.assertEqual(skipped["status"], "not_started")
        self.assertEqual(repl.sources, [])

        summary = scanner._run_vfs_inventory_if_available(
            repr({"resmgr_loaded": True})
        )
        self.assertTrue(summary["complete"])
        self.assertEqual(summary["directories"], 1)
        self.assertEqual(len(repl.sources), 1)
        self.assertEqual(len(store.rows), 2)  # directory evidence + compact summary



if __name__ == "__main__":
    unittest.main()


class NonModuleCheckpointTests(unittest.TestCase):
    def test_non_module_bindings_are_dormant_until_inventory_changes(self):
        from ai_assistant.scan_state import inventory_fingerprint, load_or_create_state, save_state
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "full_scan_state.json"
            names = ["typing.io", "typing.re"]
            save_state(path, {
                "inventory_fingerprint": inventory_fingerprint(names),
                "pending": [], "inspected": [], "unavailable": [],
                "not_loaded": [], "non_module": names, "completed": True,
            })
            same = load_or_create_state(path, names)
            self.assertEqual(same["non_module"], names)
            self.assertEqual(same["pending"], [])
            changed_names = names + ["new_module"]
            changed = load_or_create_state(path, changed_names)
            self.assertEqual(changed["non_module"], [])
            self.assertEqual(set(changed["pending"]), set(changed_names))

    def test_non_module_scan_row_does_not_count_as_unavailable(self):
        from ai_assistant.research_loop import parse_batch, BATCH_MARKER
        rows = parse_batch(BATCH_MARKER + json.dumps([
            {"module": "typing.io", "status": "non_module", "count": 0, "symbols": []}
        ]), ["typing.io"])
        self.assertEqual(rows[0]["status"], "non_module")


if __name__ == "__main__":
    unittest.main()
