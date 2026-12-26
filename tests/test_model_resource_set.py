import shutil
import tempfile
import unittest
from pathlib import Path

from include.model_resource_set import ModelResourceSet


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "res" / "objects" / "misc" / "bbox"


class ModelResourceSetTests(unittest.TestCase):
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
        return target / (stem + ".model"), target

    def test_save_without_edits_preserves_all_three_files_byte_for_byte(self):
        with tempfile.TemporaryDirectory() as temporary:
            model_path, res_root = self.copy_fixture_set(
                Path(temporary), "cylinder_10m")
            originals = {
                path.name: path.read_bytes()
                for path in res_root.iterdir()
            }
            model = ModelResourceSet(model_path, res_root=res_root)
            result = model.save()
            self.assertEqual(result["status"], "success")
            for name, original in originals.items():
                self.assertEqual((res_root / name).read_bytes(), original)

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
