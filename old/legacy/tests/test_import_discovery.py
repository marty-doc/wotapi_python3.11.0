import unittest

from ai_assistant.import_discovery import (
    IMPORT_MARKER, build_import_source, merge_candidate_names,
    parse_import_result, valid_module_name,
)


class ControlledImportTests(unittest.TestCase):
    def test_module_names_are_strictly_validated(self):
        self.assertTrue(valid_module_name("BigWorld"))
        self.assertTrue(valid_module_name("gui.mods"))
        for name in ("", "bad-name", "x;print(1)", "x y", "../x", "x."):
            self.assertFalse(valid_module_name(name))
        with self.assertRaises(ValueError):
            build_import_source("bad-name")

    def test_builder_imports_exactly_one_quoted_candidate(self):
        source = build_import_source("gui.mods")
        self.assertNotIn("\n", source)
        self.assertIn("__import__(_wot_target", source)
        self.assertIn("WOT_IMPORT_JSON:", source)
        self.assertIn("except Exception", source)
        self.assertNotIn("eval(_wot_target)", source)

    def test_parser_accepts_only_matching_marker_and_module(self):
        raw = IMPORT_MARKER + '{"module":"gui.mods","status":"imported","loaded":true,"newly_loaded":["gui.mods","dep"],"error":""}'
        result = parse_import_result(raw, "gui.mods")
        self.assertEqual(result["status"], "imported")
        self.assertEqual(result["newly_loaded"], ["gui.mods", "dep"])
        with self.assertRaises(ValueError):
            parse_import_result(raw, "other")
        with self.assertRaises(ValueError):
            parse_import_result('{"module":"gui.mods"}', "gui.mods")

    def test_failed_import_is_a_record_not_a_crash(self):
        raw = IMPORT_MARKER + '{"module":"missing.mod","status":"failed","loaded":false,"error":"ImportError: missing","newly_loaded":[]}'
        result = parse_import_result(raw, "missing.mod")
        self.assertEqual(result["status"], "failed")
        self.assertIn("ImportError", result["error"])

    def test_merge_is_stable_and_filters_invalid_names(self):
        self.assertEqual(
            merge_candidate_names(["a", "b", "bad-name"], ["b", "c"]),
            ["a", "b", "c"],
        )


if __name__ == "__main__":
    unittest.main()
