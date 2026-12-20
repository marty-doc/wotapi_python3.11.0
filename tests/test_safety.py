import unittest

from ai_assistant.safety import SCAN_TEMPLATES, get_scan_template, validate_template


class ScanSafetyTests(unittest.TestCase):
    def test_every_level_has_a_fixed_template(self):
        self.assertEqual(len(SCAN_TEMPLATES), 5)
        for level, source in SCAN_TEMPLATES.items():
            self.assertEqual(get_scan_template(level), source)
            self.assertTrue(validate_template(level, source))

    def test_lvl5_inspects_only_already_loaded_resmgr_api_surface(self):
        source = get_scan_template("lvl5_data_resources")
        self.assertIn("sys.modules.get('ResMgr')", source)
        self.assertIn("'loaded_resource_api_inventory'", source)
        self.assertIn("'imports_performed':False", source)
        self.assertIn("'callables_invoked':False", source)
        self.assertNotIn("__import__", source)
        self.assertNotIn("open(", source)

    def test_lvl2_native_probe_records_module_provenance_and_bounds_symbols(self):
        source = get_scan_template("lvl2_native_engine")
        self.assertIn("'module_type'", source)
        self.assertIn("'package_path'", source)
        self.assertIn("'symbol_count'", source)
        self.assertIn("])[:1200]", source)
        self.assertIn("WOT_NATIVE_JSON:", source)

    def test_lvl3_runtime_probe_captures_import_system_without_running_hooks(self):
        source = get_scan_template("lvl3_python_runtime")
        for field in ("'builtin_names'", "'loaded_module_names'", "'meta_path_types'",
                      "'path_hook_types'", "'importer_cache_entries'", "'version_info'"):
            self.assertIn(field, source)
        self.assertNotIn("__import__(", source)
        self.assertNotIn("find_module(", source)

    def test_lvl5_resource_probe_is_bounded_and_passive(self):
        source = get_scan_template("lvl5_data_resources")
        for field in ("'resource_modules'", "'resmgr_loaded'", "'max_modules':32",
                      "'max_symbols_per_module':300", "'resource_reads':False",
                      "'vfs_traversal':False", "'descriptors_invoked':False"):
            self.assertIn(field, source)
        self.assertNotIn("ResMgr.openSection(", source)
        self.assertNotIn("openSection(", source)
        self.assertNotIn("listDir(", source)
        self.assertNotIn("__import__(", source)

    def test_lvl4_discovery_bounds_package_paths_before_enumeration(self):
        source = get_scan_template("lvl4_python_client")
        self.assertIn("islice((m for m in sys.modules.values()", source)
        self.assertIn("[:4]", source)
        self.assertIn("[:128]", source)
        self.assertIn("'max_packages':512", source)
        self.assertNotIn("_wot_unique_paths.append", source)

    def test_modified_template_is_rejected(self):
        level = next(iter(SCAN_TEMPLATES))
        with self.assertRaises(ValueError):
            validate_template(level, SCAN_TEMPLATES[level] + "; print('extra')")


if __name__ == "__main__":
    unittest.main()
