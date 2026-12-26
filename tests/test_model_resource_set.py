import json
import shutil
import struct
import tempfile
import unittest
from pathlib import Path

from include.model_resource_set import ModelResourceSet, _node_transforms


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "res" / "objects" / "misc" / "bbox"


def make_quantized_set3_fixture():
    magic = b"\x65\x4e\xa1\x42"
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

    output = bytearray(magic)
    table = bytearray()
    for name, payload in (("vertices", bytes(vertices)), ("indices", bytes(indices))):
        output.extend(payload)
        output.extend(b"\x00" * ((-len(payload)) & 3))
        encoded_name = name.encode("ascii")
        table.extend(struct.pack("<I16xI", len(payload), len(encoded_name)))
        table.extend(encoded_name)
        table.extend(b"\x00" * ((-len(encoded_name)) & 3))
    output.extend(table)
    output.extend(struct.pack("<I", len(table)))
    return bytes(output)


class ModelResourceSetTests(unittest.TestCase):
    def test_nested_visual_node_transforms_are_composed(self):
        import xml.etree.ElementTree as ET

        visual = ET.fromstring(
            "<visual>"
            "<node><identifier>root</identifier>"
            "<transform>1 0 0 0 1 0 0 0 1 10 0 0</transform>"
            "<node><identifier>child</identifier>"
            "<transform>1 0 0 0 1 0 0 0 1 0 2 0</transform>"
            "</node></node></visual>"
        )
        transforms = _node_transforms(visual)
        self.assertEqual(transforms["root"][3], [10.0, 0.0, 0.0])
        self.assertEqual(transforms["child"][3], [10.0, 2.0, 0.0])

    def test_links_model_visual_and_primitives_resources(self):
        model = ModelResourceSet(
            FIXTURES / "cylinder_10m.model", res_root=ROOT / "res")
        report = model.validate()
        self.assertTrue(report["valid"], report)
        self.assertEqual(report["visual_count"], 1)
        self.assertEqual(report["primitive_file_count"], 1)
        self.assertEqual(report["mesh_count"], 1)
        mesh = model.meshes[0]
        self.assertEqual(mesh["vertex_count"], 74)
        self.assertEqual(len(mesh["indices"]), 204)
        self.assertEqual(mesh["node"], "Scene Root")
        self.assertEqual(mesh["materials"][0]["identifier"], "s_nd0")
        self.assertEqual(mesh["vertex_format"], "BPVTxyznuvtb")

    def copy_fixture_set(self, root, stem):
        target = root / "res" / "objects" / "misc" / "bbox"
        target.mkdir(parents=True)
        for extension in (".model", ".visual_processed", ".primitives_processed"):
            shutil.copy2(FIXTURES / (stem + extension), target / (stem + extension))
        return target / (stem + ".model"), root / "res"

    def test_readable_json_export_keeps_separate_resource_documents(self):
        with tempfile.TemporaryDirectory() as temporary:
            model_path, res_root = self.copy_fixture_set(
                Path(temporary), "cylinder_10m")
            model = ModelResourceSet(model_path, res_root=res_root)
            output = Path(temporary) / "decoded-model.json"
            result = model.export_readable_json(output)
            document = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(result["mesh_count"], 1)
            self.assertEqual(document["schema"], "wot-model-resource-set/v1")
            self.assertEqual(len(document["model_resources"]), 1)
            self.assertEqual(len(document["visual_resources"]), 1)
            self.assertEqual(len(document["primitive_resources"]), 1)
            names = {
                section["name"]
                for section in document["primitive_resources"][0]["document"]["sections"]
            }
            self.assertIn("vertices", names)
            self.assertIn("indices", names)
            self.assertEqual(document["meshes"][0]["vertex_count"], 74)

    def test_model_parent_lod_chain_is_loaded_and_saved(self):
        with tempfile.TemporaryDirectory() as temporary:
            parent_model, res_root = self.copy_fixture_set(
                Path(temporary), "cylinder_10m")
            child_path = parent_model.parent / "child.model"
            child_path.write_text(
                "<model>\n"
                "  <nodelessVisual>objects/misc/bbox/cylinder_10m</nodelessVisual>\n"
                "  <parent>objects/misc/bbox/cylinder_10m</parent>\n"
                "</model>\n",
                encoding="utf-8",
            )
            model = ModelResourceSet(child_path, res_root=res_root)
            self.assertEqual(len(model.model_resources), 2)
            self.assertEqual(len(model.visual_resources), 1)
            self.assertEqual(len(model.meshes), 1)
            result = model.save()
            saved_paths = {Path(item["path"]).name for item in result["saved_files"]}
            self.assertIn("child.model", saved_paths)
            self.assertIn("cylinder_10m.model", saved_paths)

    def test_set3_positions_are_dequantized_using_visual_bounding_box(self):
        with tempfile.TemporaryDirectory() as temporary:
            model_path, res_root = self.copy_fixture_set(
                Path(temporary), "cylinder_10m")
            primitive_path = model_path.parent / "cylinder_10m.primitives_processed"
            primitive_path.write_bytes(make_quantized_set3_fixture())

            model = ModelResourceSet(model_path, res_root=res_root)
            positions = model.meshes[0]["positions"]
            self.assertAlmostEqual(positions[1][0], 5.0, places=4)
            self.assertAlmostEqual(positions[2][1], 5.0, places=4)
            self.assertEqual(model.meshes[0]["vertex_count"], 3)
            self.assertTrue(model.validate()["valid"])

    def test_set3_untouched_save_is_byte_identical(self):
        with tempfile.TemporaryDirectory() as temporary:
            model_path, res_root = self.copy_fixture_set(
                Path(temporary), "cylinder_10m")
            primitive_path = model_path.parent / "cylinder_10m.primitives_processed"
            primitive_path.write_bytes(make_quantized_set3_fixture())
            originals = {
                path.name: path.read_bytes()
                for path in model_path.parent.iterdir()
            }
            model = ModelResourceSet(model_path, res_root=res_root)
            model.save()
            for name, original in originals.items():
                self.assertEqual((model_path.parent / name).read_bytes(), original)

    def test_save_without_edits_preserves_all_three_files_byte_for_byte(self):
        with tempfile.TemporaryDirectory() as temporary:
            model_path, res_root = self.copy_fixture_set(
                Path(temporary), "cylinder_10m")
            originals = {
                path.name: path.read_bytes()
                for path in model_path.parent.iterdir()
            }
            model = ModelResourceSet(model_path, res_root=res_root)
            result = model.save()
            self.assertEqual(result["status"], "success")
            for name, original in originals.items():
                self.assertEqual((model_path.parent / name).read_bytes(), original)

    def test_obj_import_rebuilds_a_static_mesh_and_saves_game_resources(self):
        with tempfile.TemporaryDirectory() as temporary:
            model_path, res_root = self.copy_fixture_set(
                Path(temporary), "cylinder_10m")
            obj_path = Path(temporary) / "replacement.obj"
            obj_path.write_text(
                "v 0 0 0\n"
                "v 1 0 0\n"
                "v 0 1 0\n"
                "vt 0 0\n"
                "vt 1 0\n"
                "vt 0 1\n"
                "vn 0 0 1\n"
                "f 1/1/1 2/2/1 3/3/1\n",
                encoding="utf-8",
            )
            model = ModelResourceSet(model_path, res_root=res_root)
            result = model.import_obj(obj_path)
            self.assertEqual(result["vertices"], 3)
            self.assertEqual(result["triangles"], 1)
            model.save()

            reopened = ModelResourceSet(model_path, res_root=res_root)
            self.assertEqual(reopened.meshes[0]["vertex_count"], 3)
            self.assertEqual(len(reopened.meshes[0]["indices"]), 3)
            self.assertTrue(reopened.validate()["valid"])

    def test_vertex_edit_is_saved_and_reloaded_through_the_resource_set(self):
        with tempfile.TemporaryDirectory() as temporary:
            model_path, res_root = self.copy_fixture_set(
                Path(temporary), "sphere1")
            model = ModelResourceSet(model_path, res_root=res_root)
            mesh = model.meshes[0]
            original_x = mesh["records"][0]["position"][0]
            mesh["records"][0]["position"][0] = original_x + 0.125
            result = model.save()
            self.assertEqual(result["status"], "success")

            reopened = ModelResourceSet(model_path, res_root=res_root)
            self.assertAlmostEqual(
                reopened.meshes[0]["records"][0]["position"][0],
                original_x + 0.125,
                places=5,
            )
            self.assertTrue(reopened.validate()["valid"])


if __name__ == "__main__":
    unittest.main()
