import gzip
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from tools.build_reference_catalog import build


class ReferenceTreeCatalogTests(unittest.TestCase):
    def test_extracted_tree_is_indexed_and_overrides_zip_module(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            archive = root / "scripts.zip"
            output = root / "catalog.json.gz"
            reference = root / "reference"
            (reference / "scripts" / "client").mkdir(parents=True)
            (reference / "scripts" / "common").mkdir(parents=True)
            with zipfile.ZipFile(archive, "w") as stream:
                stream.writestr("scripts/client/Sample.py",
                                "class FromZip(object):\n    pass\n")
            (reference / "scripts" / "client" / "Sample.py").write_text(
                "class FromDirectory(object):\n    pass\n", encoding="utf-8")
            (reference / "scripts" / "common" / "Extra.py").write_text(
                "def useful(value):\n    return value\n", encoding="utf-8")

            payload = build(archive, output, [reference])
            with gzip.open(output, "rt", encoding="utf-8") as stream:
                catalog = json.load(stream)

            self.assertIn("Sample", catalog["modules"])
            self.assertIn("Extra", catalog["modules"])
            self.assertEqual(catalog["modules"]["Sample"]["source_origin"],
                             "reference_directory")
            self.assertEqual(catalog["modules"]["Sample"]["path"],
                             "scripts/client/Sample.py")
            self.assertEqual(catalog["modules"]["Sample"]["symbols"][0]["name"],
                             "FromDirectory")
            self.assertEqual(payload["schema_version"], 8)
            self.assertEqual(payload["directory_module_count"], 2)
            sample_resources = [item for item in payload["resources"]
                                if item.get("path") == "scripts/client/Sample.py"]
            self.assertEqual(len(sample_resources), 1)
            self.assertEqual(sample_resources[0].get("container"), "reference")

    def test_non_python_reference_files_remain_in_resource_inventory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            archive = root / "scripts.zip"
            output = root / "catalog.json.gz"
            reference = root / "reference"
            reference.mkdir()
            (reference / "layout.xml").write_text("<layout/>", encoding="utf-8")
            with zipfile.ZipFile(archive, "w") as stream:
                stream.writestr("scripts/client/Stub.py", "class Stub: pass\n")
            payload = build(archive, output, [reference])
            self.assertTrue(any(item.get("path") == "layout.xml"
                                for item in payload["resources"]))


if __name__ == "__main__":
    unittest.main()
