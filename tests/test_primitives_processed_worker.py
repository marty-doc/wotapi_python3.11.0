import copy
import unittest
from pathlib import Path

from include.primitives_processed_worker import (
    decode_bytes, encode_document, stats, validate_document,
)


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "res" / "objects" / "misc" / "bbox"


class PrimitivesProcessedWorkerTests(unittest.TestCase):
    def load_fixture(self, name):
        return (FIXTURES / name).read_bytes()

    def find_section(self, document, name):
        return next(item for item in document["sections"]
                    if item["name"] == name)

    def test_real_wot_fixtures_decode_and_roundtrip_byte_identically(self):
        expected = {
            "cylinder_10m.primitives_processed": (74, 68, 1),
            "sphere1.primitives_processed": (121, 112, 1),
        }
        for filename, counts in expected.items():
            with self.subTest(filename=filename):
                raw = self.load_fixture(filename)
                document = decode_bytes(raw)
                summary = stats(document)
                self.assertEqual(
                    (summary["vertices"], summary["triangles"], summary["groups"]),
                    counts,
                )
                self.assertTrue(validate_document(document)["valid"])
                self.assertEqual(encode_document(document), raw)

    def test_bpvt_vertex_layout_is_decoded(self):
        document = decode_bytes(self.load_fixture(
            "cylinder_10m.primitives_processed"))
        vertices = self.find_section(document, "vertices")["decoded"]
        self.assertEqual(vertices["status"], "decoded")
        self.assertEqual(vertices["format"], "BPVTxyznuvtb")
        self.assertEqual(vertices["secondary_format"], "set3/xyznuvtbpc")
        self.assertEqual(vertices["stride"], 32)
        self.assertEqual(vertices["count"], 74)
        self.assertEqual(len(vertices["records"]), 74)
        self.assertEqual(len(vertices["records"][0]["position"]), 3)
        self.assertEqual(len(vertices["records"][0]["normal"]), 3)
        self.assertEqual(len(vertices["records"][0]["uv0"]), 2)
        self.assertIn("tangent", vertices["records"][0])
        self.assertIn("binormal", vertices["records"][0])

    def test_vertex_position_edit_rebuilds_only_the_known_vertex_section(self):
        raw = self.load_fixture("cylinder_10m.primitives_processed")
        document = decode_bytes(raw)
        vertices = self.find_section(document, "vertices")
        old_position = list(vertices["decoded"]["records"][0]["position"])
        vertices["decoded"]["records"][0]["position"][0] += 0.25

        rebuilt = encode_document(document)
        self.assertNotEqual(rebuilt, raw)
        decoded_again = decode_bytes(rebuilt)
        new_vertices = self.find_section(decoded_again, "vertices")["decoded"]
        self.assertAlmostEqual(
            new_vertices["records"][0]["position"][0],
            old_position[0] + 0.25,
            places=5,
        )
        self.assertEqual(new_vertices["count"], 74)
        self.assertTrue(validate_document(decoded_again)["valid"])

    def test_index_edit_rebuilds_triangle_buffer(self):
        raw = self.load_fixture("sphere1.primitives_processed")
        document = decode_bytes(raw)
        indices = self.find_section(document, "indices")["decoded"]
        indices["indices"][0] = 3

        rebuilt = encode_document(document)
        decoded_again = decode_bytes(rebuilt)
        indices_again = self.find_section(decoded_again, "indices")["decoded"]
        self.assertEqual(indices_again["indices"][0], 3)
        self.assertEqual(indices_again["triangle_count"], 112)
        self.assertTrue(validate_document(decoded_again)["valid"])

    def test_original_document_is_not_mutated_by_encode(self):
        raw = self.load_fixture("sphere1.primitives_processed")
        document = decode_bytes(raw)
        before = copy.deepcopy(document)
        encode_document(document)
        self.assertEqual(document, before)

    def test_invalid_magic_is_rejected(self):
        with self.assertRaises(ValueError):
            decode_bytes(b"not a primitives file")


if __name__ == "__main__":
    unittest.main()
