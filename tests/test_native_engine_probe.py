import unittest

from ai_assistant.safety import get_scan_template, validate_template


class NativeEngineProbeTests(unittest.TestCase):
    def test_native_probe_is_fixed_single_line_and_read_only(self):
        source = get_scan_template("lvl2_native_engine")
        self.assertNotIn("\n", source)
        self.assertIn("sys.modules", source)
        self.assertIn("m.__dict__", source)
        self.assertIn("WOT_NATIVE_JSON:", source)
        self.assertIn("BigWorld", source)
        self.assertIn("ResMgr", source)
        self.assertIn("'member_details'", source)
        self.assertIn("'getter_type'", source)
        self.assertIn("'setter_type'", source)
        self.assertIn("'mro'", source)
        self.assertIn("'co_filename'", source)
        self.assertIn("'co_code'", source)
        self.assertNotIn("BigWorld.player(", source)
        self.assertNotIn("openSection(", source)
        self.assertTrue(validate_template("lvl2_native_engine", source))

    def test_native_probe_cannot_be_replaced(self):
        source = get_scan_template("lvl2_native_engine")
        with self.assertRaises(ValueError):
            validate_template("lvl2_native_engine", source + "; print('unsafe')")


if __name__ == "__main__":
    unittest.main()
