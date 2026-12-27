from include.local_static_scanner import LocalStaticScanner


def build_res(root):
    package = root / "scripts" / "client" / "pkg"
    package.mkdir(parents=True)
    (package / "__init__.py").write_text(
        "class PackageType(object):\\n    pass\\n", encoding="utf-8"
    )
    (package / "mod.py").write_text(
        "import os\\n"
        "class Vehicle(object):\\n"
        "    marker = 1\\n"
        "    def drive(self, speed):\\n"
        "        return speed\\n"
        "def create_vehicle():\\n"
        "    vehicle = Vehicle()\\n"
        "    return vehicle\\n",
        encoding="utf-8",
    )
    (package / "mod.pyc").write_bytes(b"\\x03\\xf3\\r\\ncompiled")
    (package / "layout.xml").write_text(
        "<layout><panel/><panel/></layout>", encoding="utf-8"
    )
    (root / "res.zip").write_bytes(b"must not be opened")
    (root / "empty.tmp").write_bytes(b"")
    return root


def test_local_inventory_excludes_zip_and_tmp_and_reports_resources(tmp_path):
    root = build_res(tmp_path / "res")
    scanner = LocalStaticScanner(root)

    rows = list(scanner.scan_level("lvl1_architecture"))

    summary = rows[0]["data"]
    assert summary["file_count"] == 4
    assert ".zip" in summary["skipped_extensions"]
    assert ".tmp" in summary["skipped_extensions"]
    assert all(not item["path"].endswith((".zip", ".tmp")) for item in
               rows[1]["data"]["items"])


def test_local_scanner_extracts_packages_modules_types_members_and_implementation(tmp_path):
    scanner = LocalStaticScanner(build_res(tmp_path / "res"))

    packages = list(scanner.scan_level("lvl3_packages"))
    modules = list(scanner.scan_level("lvl4_modules"))
    classes = list(scanner.scan_level("lvl5_types"))
    members = list(scanner.scan_level("lvl6_members"))
    objects = list(scanner.scan_level("lvl7_objects"))
    implementations = list(scanner.scan_level("lvl8_implementation"))

    assert any(row["qualified_name"] == "pkg" for row in packages)
    module = next(row for row in modules if row["qualified_name"] == "pkg.mod")
    assert module["data"]["compiled_companion"] == "scripts/client/pkg/mod.pyc"
    assert any(row["qualified_name"] == "pkg.mod.Vehicle" for row in classes)
    assert any(row["qualified_name"] == "pkg.mod.Vehicle.drive" for row in members)
    assert any(row["data"]["call"] == "Vehicle" and
               row["data"]["runtime_instance"] is False for row in objects)
    assert any(row["qualified_name"] == "pkg.mod.create_vehicle"
               for row in implementations)


def test_local_xml_inventory_parses_root_and_duplicate_child_counts(tmp_path):
    scanner = LocalStaticScanner(build_res(tmp_path / "res"))

    rows = list(scanner.scan_level("lvl2_components"))
    xml_page = next(row for row in rows if row["record_type"] == "XMLResourcePage")
    xml = next(item for item in xml_page["data"]["items"]
               if item["path"].endswith("layout.xml"))

    assert xml["root_tag"] == "layout"
    assert xml["direct_child_tags"] == {"panel": 2}
