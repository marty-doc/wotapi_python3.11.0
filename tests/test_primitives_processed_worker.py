import copy
import struct
import unittest
from pathlib import Path

from include.primitives_processed_worker import (
    MAGIC, decode_bytes, encode_document, stats, validate_document,
)


def make_bin_section(sections):
    output = bytearray(MAGIC)
    table = bytearray()
    for name, payload in sections:
        output.extend(payload)
        output.extend(b"\x00" * ((-len(payload)) & 3))
        encoded_name = name.encode("ascii")
        table.extend(struct.pack("<I16xI", len(payload), len(encoded_name)))
        table.extend(encoded_name)
        table.extend(b"\x00" * ((-len(encoded_name)) & 3))
    output.extend(table)
    output.extend(struct.pack("<I", len(table)))
    return bytes(output)


def make_set3_fixture():
    vertex_header = b"set3/xyznuvtb".ljust(64, b"\x00")
    vertices = bytearray(vertex_header + struct.pack("<I", 3))
    pack_vertex = struct.Struct("<3h2xI2h2I")
    normal = 511 << 20
    vertices.extend(pack_vertex.pack(0, 0, 0, normal, 0, 0, normal, normal))
    vertices.extend(pack_vertex.pack(32767, 0, 0, normal, 32767, 0, normal, normal))
    vertices.extend(pack_vertex.pack(0, 32767, 0, normal, 0, 32767, normal, normal))

    index_header = b"list".ljust(64, b"\x00")
    indices = bytearray(index_header + struct.pack("<2I", 3, 1))
    indices.extend(struct.pack("<3H", 0, 1, 2))
    indices.extend(struct.pack("<4I", 0, 1, 0, 3))
    return make_bin_section([
        ("vertices", bytes(vertices)),
        ("indices", bytes(indices)),
    ])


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

    def test_quantized_set3_layout_decodes_and_roundtrips(self):
        raw = make_set3_fixture()
        document = decode_bytes(raw)
        vertices = self.find_section(document, "vertices")["decoded"]
        self.assertEqual(vertices["status"], "decoded")
        self.assertEqual(vertices["format"], "set3/xyznuvtb")
        self.assertEqual(vertices["stride"], 24)
        self.assertEqual(vertices["count"], 3)
        self.assertEqual(vertices["records"][1]["position"], [1.0, 0.0, 0.0])
        self.assertEqual(encode_document(document), raw)

    def test_quantized_set3_position_edit_uses_visual_bbox_scale(self):
        raw = make_set3_fixture()
        document = decode_bytes(raw)
        vertices = self.find_section(document, "vertices")["decoded"]
        vertices["position_scale"] = [10.0, 10.0, 10.0]
        for record in vertices["records"]:
            q = record["position_quantized"]
            record["position"] = [q[i] / 32767.0 * 10.0 for i in range(3)]
        vertices["records"][1]["position"][0] = 5.0

        rebuilt = encode_document(document)
        decoded_again = decode_bytes(rebuilt)
        quantized = self.find_section(decoded_again, "vertices")["decoded"]
        self.assertEqual(quantized["records"][1]["position_quantized"][0], 16384)
        self.assertEqual(quantized["count"], 3)

    def test_classic_bpvt_header_and_half_uv_are_decoded(self):
        primary = b"BPVT".ljust(64, b"\x00")
        secondary = b"set3/xyznuvtbpc".ljust(64, b"\x00")
        vertices = bytearray(primary + secondary + struct.pack("<I", 1))
        normal = (1023 << 22) | (1023 << 11)
        vertices.extend(struct.pack(
            "<3fI2e2I4x", 1.0, 2.0, 3.0, normal,
            0.5, 0.25, normal, normal))
        index_header = b"list".ljust(64, b"\x00")
        indices = bytearray(index_header + struct.pack("<2I", 3, 1))
        indices.extend(struct.pack("<3H", 0, 0, 0))
        indices.extend(struct.pack("<4I", 0, 1, 0, 1))
        raw = make_bin_section([
            ("vertices", bytes(vertices)), ("indices", bytes(indices))
        ])
        document = decode_bytes(raw)
        decoded = self.find_section(document, "vertices")["decoded"]
        self.assertEqual(decoded["status"], "decoded")
        self.assertEqual(decoded["secondary_format"], "set3/xyznuvtbpc")
        self.assertEqual(decoded["stride"], 32)
        self.assertEqual(decoded["records"][0]["position"], [1.0, 2.0, 3.0])
        self.assertEqual(decoded["records"][0]["uv0"], [0.5, 0.25])
        self.assertEqual(encode_document(document), raw)

    def test_bpvs_uv2_and_colour_streams_are_decoded_and_preserved(self):
        uv2 = bytearray(b"BPVSuv2".ljust(64, b"\x00"))
        uv2.extend(b"set3/uv2pc".ljust(64, b"\x00"))
        uv2.extend(struct.pack("<I", 2))
        uv2.extend(struct.pack("<4e", 0.0, 1.0, 0.5, 0.25))
        colour = bytearray(b"BPVScolour".ljust(64, b"\x00"))
        colour.extend(b"set3/colourpc".ljust(64, b"\x00"))
        colour.extend(struct.pack("<I", 2))
        colour.extend(struct.pack("<4B", 3, 2, 1, 255))
        colour.extend(struct.pack("<4B", 30, 20, 10, 128))
        raw = make_bin_section([("uv2", bytes(uv2)), ("colour", bytes(colour))])
        document = decode_bytes(raw)
        uv2_decoded = self.find_section(document, "uv2")["decoded"]
        colour_decoded = self.find_section(document, "colour")["decoded"]
        self.assertEqual(uv2_decoded["status"], "decoded")
        self.assertEqual(uv2_decoded["values"][0], [0.0, 1.0])
        self.assertEqual(colour_decoded["status"], "decoded")
        self.assertEqual(colour_decoded["values"][0], [1, 2, 3, 255])
        self.assertEqual(encode_document(document), raw)

    def test_bpvs_sidecar_values_can_be_edited_and_rebuilt(self):
        uv2 = bytearray(b"BPVSuv2".ljust(64, b"\x00"))
        uv2.extend(b"set3/uv2pc".ljust(64, b"\x00"))
        uv2.extend(struct.pack("<I", 1))
        uv2.extend(struct.pack("<2e", 0.0, 1.0))
        raw = make_bin_section([("uv2", bytes(uv2))])
        document = decode_bytes(raw)
        stream = self.find_section(document, "uv2")["decoded"]
        stream["values"][0] = [0.25, 0.75]
        rebuilt = encode_document(document)
        decoded_again = decode_bytes(rebuilt)
        value = self.find_section(decoded_again, "uv2")["decoded"]["values"][0]
        self.assertAlmostEqual(value[0], 0.25, places=3)
        self.assertAlmostEqual(value[1], 0.75, places=3)

    def test_invalid_magic_is_rejected(self):
        with self.assertRaises(ValueError):
            decode_bytes(b"not a primitives file")


if __name__ == "__main__":
    unittest.main()
