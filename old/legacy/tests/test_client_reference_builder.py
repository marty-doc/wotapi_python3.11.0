import gzip
import importlib.util
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

TOOL = Path(__file__).resolve().parents[1] / "tools" / "build_client_reference.py"
SPEC = importlib.util.spec_from_file_location("build_client_reference", TOOL)
BUILDER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BUILDER)


class ClientReferenceBuilderTests(unittest.TestCase):
    def test_builds_symbols_imports_and_reverse_edges_without_extracting(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / "scripts.zip"
            output = Path(tmp) / "client_reference.json.gz"
            source = (
                '"""Avatar module docs."""\n'
                "import BigWorld\nfrom helpers import x\n"
                "class Avatar(Base):\n"
                '    """Avatar class docs."""\n'
                "    def update(self, dt):\n"
                '        """Update method docs."""\n'
                "        pass\n"
                "def create(vehicle_id):\n    pass\n"
            )
            with zipfile.ZipFile(str(archive), "w") as z:
                z.writestr("scripts/client/Avatar.py", source)
                z.writestr("scripts/client/helpers.py", "def helper():\n    pass\n")
                z.writestr("scripts/common/__init__.py", "")
            result = BUILDER.build(str(archive), str(output))
            self.assertEqual(result["source_file_count"], 2)
            with gzip.open(str(output), "rt", encoding="utf-8") as stream:
                data = json.load(stream)
            avatar = data["modules"]["Avatar"]
            self.assertIn("BigWorld", avatar["imports"])
            self.assertIn("helpers.x", avatar["imports"])
            self.assertEqual(avatar["symbols"][0]["name"], "Avatar")
            self.assertEqual(avatar["symbols"][0]["bases"], ["Base"])
            self.assertEqual(avatar["symbols"][1]["name"], "update")
            self.assertEqual(avatar["symbols"][1]["qualname"], "Avatar.update")
            self.assertEqual(avatar["doc"], "Avatar module docs.")
            self.assertEqual(avatar["symbols"][0]["doc"], "Avatar class docs.")
            self.assertEqual(avatar["symbols"][1]["doc"], "Update method docs.")
            self.assertEqual(data["modules"]["helpers"]["imported_by_count"], 1)
            self.assertFalse((Path(tmp) / "scripts").exists())

    def test_indexes_non_python_resource_metadata_and_bounded_text_preview(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / "scripts.zip"
            output = Path(tmp) / "catalog.json.gz"
            with zipfile.ZipFile(str(archive), "w") as z:
                z.writestr("scripts/client/Avatar.py", "class Avatar(object):\\n    pass\\n")
                z.writestr("scripts/gui/layout.xml", "<root><panel id='garage'/></root>")
                z.writestr("scripts/config/settings.json", '{"enabled":true}')
                z.writestr("scripts/text/labels.yaml", "title: Garage\\n")
                z.writestr("scripts/text/texture.dds", b"\\x00\\x01binary")
            result = BUILDER.build(archive, output)
            self.assertEqual(result["resource_count"], 5)
            self.assertEqual(result["resource_extension_counts"][".xml"], 1)
            resources = {item["path"]: item for item in result["resources"]}
            self.assertIn("garage", resources["scripts/gui/layout.xml"]["preview"])
            self.assertEqual(resources["scripts/text/texture.dds"]["classification"], "binary_or_unknown")
            self.assertNotIn("preview", resources["scripts/text/texture.dds"])
            self.assertEqual(len(resources["scripts/gui/layout.xml"]["sha256"]), 20)

    def test_oversized_archive_resource_keeps_metadata_without_content_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / "scripts.zip"
            output = Path(tmp) / "catalog.json.gz"
            with zipfile.ZipFile(str(archive), "w", compression=zipfile.ZIP_STORED) as z:
                z.writestr("scripts/client/Avatar.py", "class Avatar(object):\\n    pass\\n")
                z.writestr("resources/large.dds", b"x" * (BUILDER.MAX_RESOURCE_BYTES + 1))
            result = BUILDER.build(archive, output)
            large = next(item for item in result["resources"] if item["path"] == "resources/large.dds")
            self.assertEqual(large["bytes"], BUILDER.MAX_RESOURCE_BYTES + 1)
            self.assertIsNone(large["sha256"])
            self.assertEqual(large["inventory_status"], "metadata_only_file_size_limit")

    def test_inventories_additional_directory_resource_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "reference"
            (root / "gui").mkdir(parents=True)
            (root / "gui" / "panel.xml").write_text("<panel/>", encoding="utf-8")
            (root / "settings.ini").write_text("[client]\\nmode=read-only\\n", encoding="utf-8")
            archive = Path(tmp) / "scripts.zip"
            output = Path(tmp) / "catalog.json.gz"
            with zipfile.ZipFile(str(archive), "w") as z:
                z.writestr("scripts/client/Avatar.py", "class Avatar(object):\\n    pass\\n")
            result = BUILDER.build(archive, output, [root])
            self.assertEqual(result["directory_resource_count"], 2)
            entries = {item["path"]: item for item in result["resources"]}
            self.assertIn("panel", entries["gui/panel.xml"]["preview"])
            self.assertEqual(entries["settings.ini"]["container"], "reference")

    def test_relative_imports_resolve_to_package_names(self):
        imports = BUILDER._imports(
            "from . import helpers\nfrom ..common import constants\n",
            "gui.panels.main", False
        )
        self.assertIn("gui.panels.helpers", imports)
        self.assertIn("gui.common", imports)
        self.assertIn("gui.common.constants", imports)

    def test_parses_multiline_imports_and_aliases(self):
        imports = BUILDER._imports(
            "from .subpackage import (\n    helper,\n    model as Model,\n)\n"
            "import os, sys\n",
            "client.gui.main", False
        )
        self.assertIn("client.gui.subpackage", imports)
        self.assertIn("client.gui.subpackage.helper", imports)
        self.assertIn("client.gui.subpackage.model", imports)
        self.assertIn("os", imports)
        self.assertIn("sys", imports)

    def test_root_init_and_non_client_paths_are_excluded(self):
        self.assertIsNone(BUILDER._module_name("scripts/client/__init__.py"))
        self.assertIsNone(BUILDER._module_name("scripts/other/module.py"))


    def test_supports_archive_root_layout_and_creates_output_parent(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / "scripts.zip"
            output = Path(tmp) / "generated" / "nested" / "catalog.json.gz"
            with zipfile.ZipFile(str(archive), "w") as z:
                z.writestr("client/Avatar.py", "class Avatar(object):\n    pass\n")
                z.writestr("common/__init__.py", "")
                z.writestr("../client/escape.py", "def unsafe():\n    pass\n")
                z.writestr("client/__pycache__/bad.py", "def ignored():\n    pass\n")
            result = BUILDER.build(archive, output)
            self.assertIn("Avatar", result["modules"])
            self.assertEqual(result["source_archive"]["size_bytes"], archive.stat().st_size)
            self.assertTrue(output.is_file())
            self.assertGreaterEqual(result["skipped_file_count"], 2)

    def test_duplicate_module_paths_are_deterministic_and_archive_metadata_is_written(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / "scripts.zip"
            output = Path(tmp) / "catalog.json.gz"
            with zipfile.ZipFile(str(archive), "w") as z:
                z.writestr("scripts/client/Duplicate.py", '"""first"""\\n')
                z.writestr("client/Duplicate.py", '"""second"""\\n')
            result = BUILDER.build(archive, output)
            self.assertEqual(result["source_file_count"], 1)
            self.assertEqual(result["modules"]["Duplicate"]["doc"], "second")
            self.assertEqual(len(result["source_archive"]["sha256"]), 64)



    def test_keeps_all_symbols_and_extracts_multiline_parameters_and_api_hints(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / "scripts.zip"
            output = Path(tmp) / "catalog.json.gz"
            methods = "".join(
                "    def method_%03d(self, value=None):\n        pass\n" % index
                for index in range(190)
            )
            source = (
                "import inspect\nimport struct\nfrom collections import namedtuple\n"
                "MAX_VALUE = 123\n"
                "Pair = namedtuple('Pair', ('left', 'right'))\n"
                "class Example(Base):\n"
                "    @property\n"
                "    def value(self):\n        return 1\n"
                + methods +
                "def multi_line(\n    first,\n    second=3,\n    *args,\n    **kwargs\n):\n"
                "    return struct.unpack_from('<I', b'\\x00\\x00\\x00\\x00')\n"
            )
            with zipfile.ZipFile(str(archive), "w") as z:
                z.writestr("scripts/common/Example.py", source)
            result = BUILDER.build(archive, output)
            example = result["modules"]["Example"]
            self.assertGreater(len(example["symbols"]), 180)
            multi = next(item for item in example["symbols"] if item["name"] == "multi_line")
            self.assertIn("second=3", multi["signature"])
            self.assertEqual(multi["argument_names"], ["first", "second", "args", "kwargs"])
            self.assertEqual(multi["parameters"][2]["kind"], "var_positional")
            self.assertEqual(multi["parameters"][3]["kind"], "var_keyword")
            self.assertIn("inspect", example["api_metadata"]["inspect_apis"])
            self.assertEqual(example["api_metadata"]["namedtuple_factory_calls"], 1)
            self.assertEqual(example["api_metadata"]["namedtuple_definitions"][0]["fields"], ["left", "right"])
            self.assertIn("<I", example["api_metadata"]["struct_format_strings"])
            self.assertEqual(example["constants"][0]["literal_value"], 123)
            prop = next(item for item in example["symbols"] if item["name"] == "value")
            self.assertTrue(prop["is_property"])

    def test_extracts_class_constants_and_multiline_field_registries(self):
        source = (
            "class Status(object):\n"
            "    READY = 1\n"
            "    LABEL = 'ready'\n"
            "\n"
            "class VehicleSchema(object):\n"
            "    fields = OrderedDict([\n"
            "        ('name', String(required=True)),\n"
            "        ('level', Integer(default=1)),\n"
            "    ])\n"
            "    __slots__ = ('name', 'level')\n"
            "    def validate(self, value):\n"
            "        local_value = 5\n"
        )
        symbols = BUILDER._symbols(source)
        attributes = BUILDER._class_attributes(source, symbols)
        ready = next(item for item in attributes if item["name"] == "READY")
        self.assertEqual(ready["literal_value"], 1)
        fields = next(item for item in attributes if item["name"] == "fields")
        self.assertEqual(fields["classification"], "field_registry")
        self.assertEqual(fields["field_names"], ["name", "level"])
        self.assertIn("String(required=True)", fields["expression"])
        slots = next(item for item in attributes if item["name"] == "__slots__")
        self.assertEqual(slots["literal_value"], ("name", "level"))
        self.assertFalse(any(item["name"] == "local_value" for item in attributes))

    def test_tokenizer_keeps_python27_only_syntax(self):
        source = "def legacy(value=1L):\\n    exec code in globals()\\n"
        symbols = BUILDER._symbols(source)
        self.assertEqual(len(symbols), 1)
        self.assertEqual(symbols[0]["name"], "legacy")
        self.assertIn("1L", symbols[0]["signature"])

    def test_import_inventory_is_not_truncated_at_old_limit(self):
        source = "".join("import module_%03d\n" % index for index in range(175))
        imports = BUILDER._imports(source)
        self.assertEqual(len(imports), 175)


    def test_extracts_enums_serialization_commands_events_requests_and_descriptors(self):
        source = (
            "from enum import Enum, IntFlag\n"
            "class Status(Enum):\n"
            "    READY = 1\n"
            "    FAILED = 2\n"
            "class AccessFlags(IntFlag):\n"
            "    READ = 1\n"
            "    WRITE = 2\n"
            "class VehicleSchema(object):\n"
            "    fields = OrderedDict([\n"
            "        ('name', strField(required=True)),\n"
            "        ('level', intField(default=1)),\n"
            "    ])\n"
            "class AutoProperty(object):\n"
            "    def __get__(self, instance, owner): pass\n"
            "    def __set__(self, instance, value): pass\n"
            "class VehicleRequester(object):\n"
            "    def request_vehicle(self, vehicle_id, callback=None): pass\n"
            "PLAYER_CMD_NAMES = {1: 'MOVE', 2: 'FIRE'}\n"
            "EVENT_VEHICLE_CREATED = 'vehicle_created'\n"
            "events.subscribe('vehicle_created', callback)\n"
        )
        symbols = BUILDER._symbols(source)
        attrs = BUILDER._class_attributes(source, symbols)
        constants = BUILDER._module_constants(source)
        metadata = BUILDER._static_contract_metadata(source, symbols, attrs, constants)
        enums = {item["name"]: item for item in metadata["enums"]}
        self.assertEqual(enums["Status"]["kind"], "enum")
        self.assertEqual([x["name"] for x in enums["Status"]["members"]], ["READY", "FAILED"])
        self.assertEqual(enums["AccessFlags"]["kind"], "flag")
        self.assertEqual(metadata["schemas"][0]["name"], "VehicleSchema")
        self.assertEqual(metadata["schemas"][0]["declarations"][0]["field_names"],
                         ["name", "level"])
        self.assertEqual([x["factory"] for x in metadata["serialization_fields"]],
                         ["strField", "intField"])
        self.assertEqual(metadata["descriptors"][0]["protocol"],
                         [{"method": "__get__", "signature": "def __get__(self, instance, owner):", "line": 14},
                          {"method": "__set__", "signature": "def __set__(self, instance, value):", "line": 15}])
        self.assertEqual(metadata["request_classes"][0]["name"], "VehicleRequester")
        self.assertEqual(metadata["request_methods"][0]["name"], "request_vehicle")
        self.assertEqual(metadata["command_maps"][0]["entry_count"], 2)
        self.assertEqual(metadata["event_names"], ["EVENT_VEHICLE_CREATED"])
        self.assertIn("subscribe", metadata["event_api_symbols"])
        self.assertTrue(any(x["kind"] == "inherits" for x in metadata["relation_hints"]))

if __name__ == "__main__":
    unittest.main()
