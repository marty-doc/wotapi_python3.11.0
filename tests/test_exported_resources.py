import hashlib
import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from include.resource_workspace import validate_python27_source

ROOT = Path(__file__).resolve().parents[1] / "res"
MANIFEST = ROOT / "_source_manifest.jsonl"


def digest(path):
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


class ExportedResourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not MANIFEST.is_file():
            raise unittest.SkipTest(
                "No exported-resource manifest is committed in this checkout.")
        cls.rows = [json.loads(line) for line in
                    MANIFEST.read_text(encoding="utf-8").splitlines() if line]

    def test_decoded_xml_and_hashes(self):
        rows = [r for r in self.rows if r.get("source_kind") == "decoded_package_member"]
        self.assertTrue(rows)
        for row in rows:
            source = ROOT / row["source_project_path"]
            output = ROOT / row["decoded_project_path"]
            with self.subTest(path=str(output)):
                self.assertTrue(source.is_file())
                ET.parse(str(output))
                self.assertEqual(digest(output), row["decoded_sha256"])
                if row.get("in_place_replacement"):
                    self.assertEqual(source, output)
                    self.assertFalse(source.with_name(
                        source.stem + "_dec" + source.suffix).exists())
                else:
                    self.assertEqual(digest(source), row["source_sha256"])

    def test_decompiled_sources_parse_as_python27(self):
        rows = [r for r in self.rows if r.get("source_kind") == "decompiled_python_bytecode"]
        self.assertTrue(rows)
        for row in rows:
            source = ROOT / row["source_project_path"]
            output = ROOT / row["decompiled_project_path"]
            with self.subTest(path=str(output)):
                self.assertTrue(source.is_file())
                text = output.read_text(encoding="utf-8")
                result = validate_python27_source(text)
                self.assertTrue(result["valid"], result["error"])
                self.assertFalse(any(line == "return" for line in text.splitlines()[-3:]))
                self.assertEqual(digest(source), row["source_sha256"])
                self.assertEqual(digest(output), row["decompiled_sha256"])

    def test_manifest_has_no_absolute_client_path(self):
        for row in self.rows:
            value = row.get("package_source", "")
            with self.subTest(value=value):
                self.assertNotRegex(value, r"^[A-Za-z]:[\\\\/]")
                self.assertFalse(value.startswith(("/", "\\\\")))
                self.assertNotIn("World_of_Tanks_", value)


if __name__ == "__main__":
    unittest.main()
