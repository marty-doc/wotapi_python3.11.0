import json
import unittest

from ai_assistant.native_evidence import parse_native_probe


class NativeEvidenceTests(unittest.TestCase):
    def test_parses_only_allowlisted_module_rows(self):
        payload = [
            {"module": "BigWorld", "loaded": True, "file": "BigWorld.pyd",
             "symbols": [{"name": "player", "kind": "builtin_function_or_method",
                          "callable": True, "bases": [], "members": []}]},
            {"module": "not_allowed", "loaded": True},
            {"module": "ResMgr", "loaded": False},
        ]
        rows = parse_native_probe("banner\\nWOT_NATIVE_JSON:" + json.dumps(payload))
        self.assertEqual([row["module"] for row in rows], ["BigWorld", "ResMgr"])
        self.assertTrue(rows[0]["symbols"][0]["callable"])
        self.assertFalse(rows[1]["loaded"])

    def test_absent_marker_is_not_a_structured_result(self):
        self.assertEqual(parse_native_probe("ordinary REPL output"), [])

    def test_malformed_marker_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_native_probe("WOT_NATIVE_JSON:{broken")

    def test_duplicate_and_untrusted_symbols_are_bounded(self):
        payload = [
            {"module": "GUI", "loaded": True,
             "symbols": [{"name": "x", "members": ["m" * 500] * 100}]},
            {"module": "GUI", "loaded": False},
        ]
        row = parse_native_probe("WOT_NATIVE_JSON:" + json.dumps(payload))[0]
        self.assertEqual(len(row["symbols"]), 1)
        self.assertLessEqual(len(row["symbols"][0]["members"]), 60)
        self.assertLessEqual(len(row["symbols"][0]["members"][0]), 200)


if __name__ == "__main__":
    unittest.main()
