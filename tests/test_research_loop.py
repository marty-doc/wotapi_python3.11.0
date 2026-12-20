import unittest

from ai_assistant.research_loop import (
    BATCH_MARKER,
    build_batch_source,
    build_shallow_batch_source,
    parse_batch,
    parse_inventory,
    parse_inventory_result,
    prioritize_modules,
)


class ResearchLoopTests(unittest.TestCase):
    def test_inventory_filters_invalid_and_duplicates(self):
        raw = "{'loaded_module_names':['BigWorld','gui.mods','bad-name','BigWorld']}"
        self.assertEqual(parse_inventory(raw), ["BigWorld", "gui.mods"])

    def test_inventory_reports_truncation_and_total(self):
        raw = "{'loaded_module_names':['zmod','BigWorld','ResMgr']}"
        result = parse_inventory_result(raw, limit=2)
        self.assertEqual(result["total_count"], 3)
        self.assertTrue(result["truncated"])
        self.assertEqual(result["names"], ["zmod", "BigWorld"])

    def test_inventory_classifies_none_only_repl_output(self):
        with self.assertRaisesRegex(ValueError, "None-only expression results"):
            parse_inventory_result("[None, None, None, None]")

    def test_inventory_keeps_builtin_and_loaded_names_separate(self):
        raw = "{'builtin_module_names':['BigWorld','Math','_native'], 'loaded_module_names':['BigWorld','sys','gui.mods']}"
        result = parse_inventory_result(raw)
        self.assertEqual(result["builtin_names"], ["BigWorld", "Math", "_native"])
        self.assertEqual(result["names"], ["BigWorld", "sys", "gui.mods"])
        self.assertEqual(result["builtin_total_count"], 3)
        self.assertEqual(result["total_count"], 3)

    def test_priority_places_engine_and_runtime_modules_first(self):
        names = ["zmod", "gui.mods", "BigWorld", "sys", "ResMgr"]
        ordered = prioritize_modules(names)
        self.assertEqual(ordered[:3], ["BigWorld", "ResMgr", "sys"])
        self.assertIn("gui.mods", ordered)

    def test_batch_builder_is_single_line_and_safe(self):
        source = build_batch_source(["BigWorld", "gui.mods"])
        self.assertNotIn("\n", source)
        self.assertIn("sys.modules.get(n)", source)
        self.assertIn("types.ModuleType", source)
        self.assertNotIn("m.__dict__", source)
        self.assertIn("_wot_dict(m)", source)
        self.assertIn("getattr(o,'__dict__',{})", source)
        self.assertIn("if isinstance(m,types.ModuleType) else []", source)
        self.assertIn("_wot_dict(v)", source)
        self.assertIn("getattr(v,'__bases__',())", source)
        self.assertIn("'member_details'", source)
        self.assertIn("'getter_type'", source)
        self.assertIn("'mro'", source)
        self.assertIn("getattr(v,'func_code',None)", source)
        self.assertIn(BATCH_MARKER, source)
        compile(source, "<generated-repl>", "exec")
        with self.assertRaises(ValueError):
            build_batch_source(["bad-name"])
        with self.assertRaises(ValueError):
            build_batch_source(["m%d" % n for n in range(9)])

    def test_shallow_batch_avoids_class_descriptor_introspection(self):
        source = build_shallow_batch_source(["badmodule"])
        self.assertIn("_wot_shallow=True", source)
        self.assertIn("dir(m)", source)
        self.assertIn("'details':[]", source)
        self.assertNotIn("getattr(v,'__dict__'", source)
        compile(source, "<generated-shallow-repl>", "exec")

    def test_response_requires_explicit_marker_and_only_requested_names(self):
        raw = BATCH_MARKER + '[{"module":"BigWorld","status":"ok","count":2,"symbols":["player"]},{"module":"fake","count":1}]'
        rows = parse_batch(raw, ["BigWorld"])
        self.assertEqual([r["module"] for r in rows], ["BigWorld"])
        self.assertEqual(rows[0]["status"], "ok")
        with self.assertRaises(ValueError):
            parse_batch('[{"module":"BigWorld","status":"ok"}]', ["BigWorld"])

    def test_batch_preserves_bounded_python_function_source_metadata(self):
        raw = BATCH_MARKER + '[{"module":"BigWorld","status":"ok","count":1,"symbols":["stime"],"details":[{"name":"stime","kind":"function","filename":"scripts/common/bwdeprecations.py","firstlineno":22,"argcount":0,"args":[],"code_names":["time"],"code_varnames":[],"bytecode_length":0}]}]'
        row = parse_batch(raw, ["BigWorld"])[0]
        detail = row["details"][0]
        self.assertEqual(detail["filename"], "scripts/common/bwdeprecations.py")
        self.assertEqual(detail["firstlineno"], 22)
        self.assertEqual(detail["code_names"], ["time"])
        self.assertEqual(detail["code_varnames"], [])
        self.assertEqual(detail["bytecode_length"], 0)

    def test_missing_module_row_is_not_fabricated(self):
        raw = BATCH_MARKER + '[{"module":"gui.mods","status":"not_loaded","count":0,"symbols":[]}]'
        rows = parse_batch(raw, ["gui.mods"])
        self.assertEqual(rows[0]["status"], "not_loaded")
        self.assertEqual(rows[0]["count"], 0)



    def test_default_inventory_parser_does_not_truncate_large_lists(self):
        names = ["module_%05d" % index for index in range(20005)]
        result = parse_inventory_result(repr({"loaded_module_names": names}))
        self.assertEqual(result["total_count"], len(names))
        self.assertEqual(len(result["names"]), len(names))
        self.assertFalse(result["truncated"])

    def test_discovered_candidates_are_bounded_and_report_truncation(self):
        names = ["candidate_%05d" % index for index in range(5100)]
        candidates = [(name, False, "FileFinder", "C:/wot") for name in names]
        raw = repr({
            "loaded_module_names": [],
            "discovered_module_names": names,
            "module_candidates": candidates,
        })
        result = parse_inventory_result(raw)
        self.assertEqual(result["discovered_total_count"], 5100)
        self.assertEqual(len(result["discovered_names"]), 5000)
        self.assertTrue(result["discovery_truncated"])
        self.assertEqual(result["module_candidates_total_count"], 5100)
        self.assertEqual(len(result["module_candidates"]), 5000)
        self.assertTrue(result["module_candidates_truncated"])

if __name__ == "__main__":
    unittest.main()
