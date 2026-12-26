import unittest
from pathlib import Path

from include.havok_worker import HavokFormatError, HavokWorker
from include.model_resource_set import ModelResourceSet


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "res" / "objects" / "misc" / "bbox"


class HavokWorkerTests(unittest.TestCase):
    def setUp(self):
        self.worker = HavokWorker()

    def test_real_wot_havok_fixtures_are_lossless_and_report_sdk_header(self):
        for name in ("cylinder_10m.havok", "sphere1.havok"):
            with self.subTest(name=name):
                source = (FIXTURES / name).read_bytes()
                document = self.worker.decode(source)
                self.assertEqual(document["format"], "HavokTAG0")
                self.assertEqual(document["sdk_version"], "20200200")
                self.assertEqual(self.worker.encode(document), source)
                self.assertTrue(self.worker.validate(source)["valid"])
                self.assertFalse(document["collision_objects_decoded"])

    def test_invalid_resource_is_rejected(self):
        with self.assertRaises(HavokFormatError):
            self.worker.decode(b"not a Havok resource")

    def test_model_resource_set_discovers_same_basename_havok_as_inferred(self):
        model_path = FIXTURES / "cylinder_10m.model"
        resource_set = ModelResourceSet(model_path, ROOT / "res")
        self.assertEqual(len(resource_set.havok_resources), 1)
        resource = resource_set.havok_resources[0]
        self.assertEqual(resource["path"].name, "cylinder_10m.havok")
        self.assertEqual(
            resource["association"]["confidence"], "inferred")
        self.assertIsNotNone(resource["document"])

    def test_readable_export_includes_havok_header_and_provenance(self):
        import json
        import tempfile

        resource_set = ModelResourceSet(
            FIXTURES / "sphere1.model", ROOT / "res")
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "model.json"
            resource_set.export_readable_json(target)
            payload = json.loads(target.read_text(encoding="utf-8"))
        self.assertEqual(len(payload["havok_resources"]), 1)
        self.assertEqual(
            payload["havok_resources"][0]["association"]["confidence"],
            "inferred")
        self.assertEqual(
            payload["havok_resources"][0]["document"]["sdk_version"],
            "20200200")


if __name__ == "__main__":
    unittest.main()
