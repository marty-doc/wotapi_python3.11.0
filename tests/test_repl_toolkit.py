import unittest

from ai_assistant import repl_toolkit


class ReplToolkitTests(unittest.TestCase):

    def test_catalog_covers_requested_capabilities(self):
        ids = set(item["id"] for item in repl_toolkit.capability_catalog())
        for expected in (
            "runtime.inventory", "namespace.module_dict", "namespace.dir",
            "namespace.mapping", "namespace.attribute_lookup",
            "object.classification", "object.class_hierarchy",
            "function.signature", "function.code_object", "function.bytecode",
            "function.source", "documentation", "filesystem.directories",
            "resources.packed", "resources.resmgr", "serialization.formats", "errors.contracts",
        ):
            self.assertIn(expected, ids)

    def test_probe_builders_generate_valid_python(self):
        probes = (
            repl_toolkit.build_runtime_inventory_probe(),
            repl_toolkit.build_module_namespace_probe("sys"),
            repl_toolkit.build_instance_dict_probe("sys", "modules"),
            repl_toolkit.build_resmgr_section_probe("scripts/common/"),
            repl_toolkit.build_object_classification_probe("sys", "version"),
            repl_toolkit.build_class_structure_probe("collections", "Counter"),
            repl_toolkit.build_function_detail_probe("json", "loads"),
            repl_toolkit.build_documentation_probe("json", "loads"),
            repl_toolkit.build_directory_listing_probe("."),
            repl_toolkit.build_directory_page_probe(".", 0, 50),
            repl_toolkit.build_disassembly_probe("json", "loads"),
            repl_toolkit.build_error_capture_probe(),
            repl_toolkit.build_resource_api_probe(),
            repl_toolkit.build_dir_probe("sys", "version"),
            repl_toolkit.build_getattr_probe("sys", "version", "real"),
        )
        for source in probes:
            compile(source, "<repl-toolkit-test>", "exec")

    def test_dynamic_probes_are_explicitly_marked(self):
        by_id = dict((item["id"], item) for item in repl_toolkit.capability_catalog())
        self.assertEqual(by_id["namespace.dir"]["risk"], "dynamic")
        self.assertEqual(by_id["namespace.attribute_lookup"]["risk"], "dynamic")
        self.assertEqual(by_id["errors.contracts"]["risk"], "capture_only")

    def test_invalid_names_are_rejected(self):
        with self.assertRaises(ValueError):
            repl_toolkit.build_module_namespace_probe("sys; import os")
        with self.assertRaises(ValueError):
            repl_toolkit.build_object_classification_probe("sys", "__import__('os')")

    def test_unknown_probe_is_rejected(self):
        with self.assertRaises(ValueError):
            repl_toolkit.build_probe("arbitrary.python", source="print(1)")


if __name__ == "__main__":
    unittest.main()
