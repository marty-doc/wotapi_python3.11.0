import struct
import tempfile
import unittest
import zipfile
from pathlib import Path

from include.package_inventory import (
    build_client_inventory,
    export_package_inventory_entries,
    load_client_inventory,
    PackageBrowserWindow,
)
from include.resource_workspace import decode_packed_resource


class PackageInventoryTests(unittest.TestCase):
    def _client(self, root):
        package_dir = root / "res" / "packages"
        package_dir.mkdir(parents=True)
        (root / "paths.xml").write_text("<paths />", encoding="utf-8")
        package = package_dir / "scripts.pkg"
        with zipfile.ZipFile(str(package), "w", compression=zipfile.ZIP_STORED) as archive:
            archive.writestr("scripts/", b"")
            archive.writestr("scripts/entities.xml", b"<entities />")
            archive.writestr("scripts/item_defs/avatar.pyc", b"bytecode")
        return package

    def test_export_selection_uses_only_checked_extensions_not_tree_selection(self):
        browser = object.__new__(PackageBrowserWindow)

        class Variable:
            def __init__(self, value):
                self.value = value

            def get(self):
                return self.value

        first = {
            "kind": "package_file", "extension": ".pyc",
            "package_path": "one.pkg", "member_path": "scripts/a.pyc",
            "archive_index": 0,
        }
        second = {
            "kind": "package_file", "extension": ".pyc",
            "package_path": "two.pkg", "member_path": "scripts/b.pyc",
            "archive_index": 0,
        }
        third = {
            "kind": "package_file", "extension": ".xml",
            "package_path": "three.pkg", "member_path": "scripts/c.xml",
            "archive_index": 0,
        }
        browser.inventory = {"entries": [first, second, third]}
        browser.extension_vars = {
            ".pyc": Variable(True),
            ".xml": Variable(False),
        }
        # Deliberately select a single tree item: it must be ignored.
        browser.tree = type("Tree", (), {
            "selection": lambda self: ("selected-one-file",)
        })()
        browser.file_nodes = {"selected-one-file": third}
        browser.folder_nodes = {}

        selected = browser._selected_entries()

        self.assertEqual(selected, [first, second])

    def test_export_selection_requires_at_least_one_checked_extension(self):
        browser = object.__new__(PackageBrowserWindow)
        browser.inventory = {"entries": []}
        browser.extension_vars = {".pyc": type(
            "Variable", (), {"get": lambda self: False})()}

        with self.assertRaisesRegex(ValueError, "Tick at least one"):
            browser._selected_entries()

    def test_inventory_includes_client_tree_and_nested_package_members(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            client = base / "client"
            client.mkdir()
            package = self._client(client)
            original_package = package.read_bytes()
            inventory_path = base / "project" / "res" / "client_inventory.jsonl"

            result = build_client_inventory(client, inventory_path)
            loaded = load_client_inventory(inventory_path, expected_root=client)

            self.assertTrue(result["summary"]["complete"])
            self.assertEqual(result["summary"]["package_count"], 1)
            self.assertEqual(result["summary"]["totals"]["package_files"], 2)
            self.assertEqual(result["summary"]["package_extension_counts"][".xml"], 1)
            self.assertEqual(result["summary"]["package_extension_counts"][".pyc"], 1)
            self.assertTrue(any(
                row.get("kind") == "client_file" and row.get("relative_path") == "paths.xml"
                for row in loaded["entries"]))
            self.assertTrue(any(
                row.get("kind") == "package_file" and
                row.get("member_path") == "scripts/item_defs/avatar.pyc"
                for row in loaded["entries"]))
            self.assertEqual(package.read_bytes(), original_package)

    def test_inventory_rejects_wrong_client_root(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            client = base / "client"
            client.mkdir()
            self._client(client)
            inventory_path = base / "project" / "res" / "client_inventory.jsonl"
            build_client_inventory(client, inventory_path)
            with self.assertRaisesRegex(ValueError, "different client"):
                load_client_inventory(inventory_path, expected_root=base)

    def test_export_preserves_virtual_path_and_package_source(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            client = base / "client"
            client.mkdir()
            package = self._client(client)
            original_package = package.read_bytes()
            inventory_path = base / "project" / "res" / "client_inventory.jsonl"
            res_root = base / "project" / "res"
            build_client_inventory(client, inventory_path)
            inventory = load_client_inventory(inventory_path, expected_root=client)
            selected = [
                row for row in inventory["entries"]
                if row.get("kind") == "package_file" and
                row.get("member_path") == "scripts/entities.xml"
            ]

            exported = export_package_inventory_entries(client, res_root, selected)

            target = res_root / "scripts" / "entities.xml"
            self.assertEqual(len(exported), 1)
            self.assertEqual(target.read_bytes(), b"<entities />")
            self.assertEqual(package.read_bytes(), original_package)
            self.assertTrue((res_root / "_source_manifest.jsonl").is_file())

    def test_export_preserves_package_named_top_level_directory(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            client = base / "client"
            package_dir = client / "res" / "packages"
            package_dir.mkdir(parents=True)
            package = package_dir / "advent_calendar.pkg"
            with zipfile.ZipFile(
                    str(package), "w", compression=zipfile.ZIP_STORED) as archive:
                archive.writestr(
                    "advent_calendar/scripts/client/__init__.py", b"# client")
            res_root = base / "project" / "res"
            inventory_path = res_root / "client_inventory.jsonl"
            build_client_inventory(client, inventory_path)
            inventory = load_client_inventory(inventory_path, expected_root=client)
            selected = [
                row for row in inventory["entries"]
                if row.get("kind") == "package_file"
            ]

            exported = export_package_inventory_entries(client, res_root, selected)

            expected = res_root / "advent_calendar" / "scripts" / "client" / "__init__.py"
            self.assertEqual(len(exported), 1)
            self.assertEqual(Path(exported[0]["path"]), expected)
            self.assertEqual(expected.read_bytes(), b"# client")
            self.assertEqual(exported[0]["member_path"],
                             "advent_calendar/scripts/client/__init__.py")

    def test_export_preserves_package_named_wrapper_directory(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            client = base / "client"
            package_dir = client / "res" / "packages"
            package_dir.mkdir(parents=True)
            package = package_dir / "comp7.pkg"
            with zipfile.ZipFile(
                    str(package), "w", compression=zipfile.ZIP_STORED) as archive:
                archive.writestr(
                    "comp7/scripts/item_defs/vehicles/common/vehicle_comp7.xml",
                    b"<vehicle />")
            res_root = base / "project" / "res"
            inventory_path = res_root / "client_inventory.jsonl"
            build_client_inventory(client, inventory_path)
            inventory = load_client_inventory(inventory_path, expected_root=client)
            selected = [
                row for row in inventory["entries"]
                if row.get("kind") == "package_file"
            ]

            exported = export_package_inventory_entries(client, res_root, selected)

            expected = (res_root / "comp7" / "scripts" / "item_defs" / "vehicles" /
                        "common" / "vehicle_comp7.xml")
            self.assertEqual(len(exported), 1)
            self.assertEqual(Path(exported[0]["path"]), expected)
            self.assertEqual(expected.read_bytes(), b"<vehicle />")
            self.assertTrue((res_root / "comp7").is_dir())

    def test_export_preserves_internal_directories_without_package_root(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            client = base / "client"
            package_dir = client / "res" / "packages"
            package_dir.mkdir(parents=True)
            package = package_dir / "advent_calendar.pkg"
            with zipfile.ZipFile(
                    str(package), "w", compression=zipfile.ZIP_STORED) as archive:
                archive.writestr(
                    "scripts/advent_calendar/scripts/client/__init__.py",
                    b"# client")
                archive.writestr(
                    "advent_calendar/scripts/client/wrapped.py",
                    b"# wrapped")
            res_root = base / "project" / "res"
            inventory_path = res_root / "client_inventory.jsonl"
            build_client_inventory(client, inventory_path)
            inventory = load_client_inventory(inventory_path, expected_root=client)
            selected = [
                row for row in inventory["entries"]
                if row.get("kind") == "package_file"
            ]

            exported = export_package_inventory_entries(client, res_root, selected)

            nested = (res_root / "scripts" / "advent_calendar" / "scripts" /
                      "client" / "__init__.py")
            wrapped = (res_root / "advent_calendar" / "scripts" /
                       "client" / "wrapped.py")
            self.assertEqual(len(exported), 2)
            self.assertEqual(nested.read_bytes(), b"# client")
            self.assertEqual(wrapped.read_bytes(), b"# wrapped")

    def test_export_replaces_existing_project_file(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            client = base / "client"
            package = self._client(client)
            inventory_path = base / "project" / "res" / "client_inventory.jsonl"
            res_root = base / "project" / "res"
            target = res_root / "scripts" / "entities.xml"
            target.parent.mkdir(parents=True)
            target.write_bytes(b"old project copy")
            build_client_inventory(client, inventory_path)
            inventory = load_client_inventory(inventory_path, expected_root=client)
            selected = [
                row for row in inventory["entries"]
                if row.get("kind") == "package_file" and
                row.get("member_path") == "scripts/entities.xml"
            ]

            exported = export_package_inventory_entries(client, res_root, selected)

            self.assertEqual(len(exported), 1)
            self.assertEqual(target.read_bytes(), b"<entities />")
            with zipfile.ZipFile(str(package), "r") as archive:
                self.assertEqual(
                    archive.read("scripts/entities.xml"), b"<entities />")

    def test_each_file_is_processed_immediately_after_export(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            client = base / "client"
            packages = client / "res" / "packages"
            packages.mkdir(parents=True)
            package = packages / "ordered.pkg"
            with zipfile.ZipFile(
                    str(package), "w", compression=zipfile.ZIP_STORED) as archive:
                archive.writestr("a.xml", b"first")
                archive.writestr("b.xml", b"second")
            inventory_path = base / "project" / "res" / "client_inventory.jsonl"
            res_root = base / "project" / "res"
            build_client_inventory(client, inventory_path)
            inventory = load_client_inventory(inventory_path, expected_root=client)
            selected = [
                row for row in inventory["entries"]
                if row.get("kind") == "package_file"
            ]
            observed = []

            def process_immediately(result):
                exported = Path(result["path"])
                observed.append((result["relative_path"], exported.read_bytes()))

            results = export_package_inventory_entries(
                client, res_root, selected, after_export=process_immediately)

            self.assertEqual(len(results), 2)
            self.assertEqual(observed, [
                ("a.xml", b"first"), ("b.xml", b"second")])

    def test_reexport_replaces_source_and_decoded_sibling_before_next_file(self):
        # Minimal PackedSection v0: one child named "child" with text "new".
        packed = (
            struct.pack("<I", 0x62A14E45) + b"\x00" +
            b"child\x00\x00" +
            struct.pack("<HI", 1, 0) +
            struct.pack("<HI", 0, 0x10000003) + b"new"
        )
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            client = base / "client"
            package_dir = client / "res" / "packages"
            package_dir.mkdir(parents=True)
            package = package_dir / "refresh.pkg"
            with zipfile.ZipFile(
                    str(package), "w", compression=zipfile.ZIP_STORED) as archive:
                archive.writestr("scripts/entities.xml", packed)
                archive.writestr("scripts/next.xml", b"<next />")

            res_root = base / "project" / "res"
            source = res_root / "scripts" / "entities.xml"
            decoded = res_root / "scripts" / "entities_dec.xml"
            source.parent.mkdir(parents=True)
            source.write_bytes(b"stale source")
            decoded.write_bytes(b"stale decoded result")
            inventory_path = res_root / "client_inventory.jsonl"
            build_client_inventory(client, inventory_path)
            inventory = load_client_inventory(inventory_path, expected_root=client)
            selected = [
                row for row in inventory["entries"]
                if row.get("kind") == "package_file"
            ]
            processed = []

            def decode_before_continuing(result):
                exported = Path(result["path"])
                if exported.name == "entities.xml":
                    outcome = decode_packed_resource(
                        exported, res_root, overwrite=True)
                    processed.append((
                        exported.read_bytes(),
                        outcome["replaced_exported_xml"],
                    ))
                else:
                    # The next entry is reached only after the prior XML has
                    # been decoded in place and its temporary sibling removed.
                    processed.append((
                        exported.name, source.read_bytes(), decoded.exists()))

            results = export_package_inventory_entries(
                client, res_root, selected, after_export=decode_before_continuing)

            self.assertEqual(len(results), 2)
            self.assertIn(b">new<", source.read_bytes())
            self.assertFalse(decoded.exists())
            self.assertIn(b">new<", processed[0][0])
            self.assertTrue(processed[0][1])
            self.assertEqual(processed[1][0], "next.xml")
            self.assertEqual(processed[1][1], source.read_bytes())
            self.assertFalse(processed[1][2])
            self.assertFalse(any(
                result.get("post_process_error") for result in results))

    def test_duplicate_virtual_paths_across_packages_are_overwritten_in_order(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            client = base / "client"
            packages = client / "res" / "packages"
            packages.mkdir(parents=True)
            for name, payload in (("one.pkg", b"one"), ("two.pkg", b"two")):
                with zipfile.ZipFile(
                        str(packages / name), "w",
                        compression=zipfile.ZIP_STORED) as archive:
                    archive.writestr("scripts/shared.xml", payload)
            res_root = base / "project" / "res"
            inventory_path = res_root / "client_inventory.jsonl"
            build_client_inventory(client, inventory_path)
            inventory = load_client_inventory(inventory_path, expected_root=client)
            selected = [
                row for row in inventory["entries"]
                if row.get("kind") == "package_file"
            ]
            observed = []

            def record_export(result):
                observed.append(Path(result["path"]).read_bytes())

            results = export_package_inventory_entries(
                client, res_root, selected, after_export=record_export)

            target = res_root / "scripts" / "shared.xml"
            self.assertEqual(len(results), 2)
            self.assertEqual(observed, [b"one", b"two"])
            self.assertEqual(target.read_bytes(), b"two")


if __name__ == "__main__":
    unittest.main()
