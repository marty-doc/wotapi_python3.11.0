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

    def test_preserves_native_docs_mro_and_property_accessors(self):
        payload = [{
            "module": "BigWorld", "loaded": True,
            "symbols": [{
                "name": "BaseCamera", "kind": "pybind11_type",
                "callable": True, "doc": "camera docs",
                "bases": ["InputHandler"],
                "mro": ["BaseCamera", "InputHandler", "object"],
                "members": ["direction", "render"],
                "member_details": [
                    {"name": "direction", "kind": "property", "is_property": True,
                     "getter": True, "setter": False,
                     "getter_type": "builtin_function_or_method"},
                    {"name": "render", "kind": "instancemethod", "callable": True,
                     "doc": "render(self) -> None"},
                ],
            }],
        }]
        row = parse_native_probe("WOT_NATIVE_JSON:" + json.dumps(payload))[0]
        symbol = row["symbols"][0]
        self.assertEqual(symbol["mro"][0], "BaseCamera")
        self.assertEqual(symbol["doc"], "camera docs")
        direction = next(x for x in row["member_details"] if x["name"] == "direction")
        self.assertTrue(direction["is_property"])
        self.assertTrue(direction["getter"])
        self.assertFalse(direction["setter"])
        self.assertEqual(direction["getter_type"], "builtin_function_or_method")

    def test_absent_marker_is_not_a_structured_result(self):
        self.assertEqual(parse_native_probe("ordinary REPL output"), [])

    def test_malformed_marker_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_native_probe("WOT_NATIVE_JSON:{broken")

    def test_duplicate_symbols_are_deduplicated_without_truncating_metadata(self):
        payload = [
            {"module": "GUI", "loaded": True,
             "symbols": [{"name": "x", "members": ["m" * 500] * 100}]},
            {"module": "GUI", "loaded": False},
        ]
        row = parse_native_probe("WOT_NATIVE_JSON:" + json.dumps(payload))[0]
        self.assertEqual(len(row["symbols"]), 1)
        self.assertEqual(len(row["symbols"][0]["members"]), 100)
        self.assertEqual(len(row["symbols"][0]["members"][0]), 500)


if __name__ == "__main__":
    unittest.main()
