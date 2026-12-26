import json
import base64
import io
import struct
import tempfile
import types
import sys
import unittest
import zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

from include.resource_workspace import (
    decode_packed_resource,
    decode_packed_section_bytes,
    decode_packed_section_metadata,
    encode_packed_section_metadata,
    export_packed_metadata_resource,
    encode_packed_metadata_resource,
    decompile_pyc_resource,
    extract_zip_members,
    list_zip_members,
    _safe_relative_path,
    normalize_decompiled_python27_source,
    validate_python27_source,
    _portable_package_source,
)


def packed_section_fixture():
    """Build a minimal PackedSection v0 root with one UTF-8 string child."""
    magic = struct.pack("<I", 0x62A14E45)
    string_table = b"child\x00\x00"
    root_header = struct.pack("<HI", 1, 0)
    child_record = struct.pack("<HI", 0, 0x10000003)
    return magic + b"\x00" + string_table + root_header + child_record + b"abc"


class ResourceWorkspaceTests(unittest.TestCase):
    def test_unsafe_member_paths_are_rejected(self):
        for value in ("../escape.xml", "/absolute.xml", "C:\\\\outside.xml"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    _safe_relative_path(value)

    def test_selective_extraction_preserves_virtual_path(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            package = base / "scripts.pkg"
            destination = base / "res"
            with zipfile.ZipFile(str(package), "w") as archive:
                archive.writestr("scripts/entities.xml", b"entity-data")
                archive.writestr("scripts/unused.xml", b"unused-data")

            result = extract_zip_members(
                package, destination, ["scripts/entities.xml"])

            self.assertEqual(len(result), 1)
            self.assertEqual(
                (destination / "scripts" / "entities.xml").read_bytes(),
                b"entity-data")
            self.assertFalse(
                (destination / "scripts" / "unused.xml").exists())
            manifest = destination / "_source_manifest.jsonl"
            rows = [json.loads(line) for line in manifest.read_text(
                encoding="utf-8").splitlines()]
            self.assertEqual(rows[0]["project_path"], "scripts/entities.xml")

    def test_selective_extraction_preserves_complete_package_path(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            destination = base / "res"
            cases = (
                ("comp7.pkg",
                 "comp7/scripts/item_defs/vehicles/common/vehicle_comp7.xml",
                 "comp7/scripts/item_defs/vehicles/common/vehicle_comp7.xml",
                 b"<vehicle />"),
                ("vehicles.pkg", "vehicles/scripts/client.pyc",
                 "vehicles/scripts/client.pyc", b"bytecode"),
                ("gui.pkg", "gui/flash/interface.dds",
                 "gui/flash/interface.dds", b"texture"),
            )
            for package_name, member, expected, payload in cases:
                package = base / package_name
                with zipfile.ZipFile(
                        str(package), "w", compression=zipfile.ZIP_STORED) as archive:
                    archive.writestr(member, payload)

                result = extract_zip_members(
                    package, destination, [member], overwrite=True)

                target = destination / expected
                self.assertEqual(len(result), 1)
                self.assertEqual(target.read_bytes(), payload)

    def test_compressed_pkg_member_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            package = Path(temporary) / "compressed.pkg"
            with zipfile.ZipFile(
                    str(package), "w", compression=zipfile.ZIP_DEFLATED) as archive:
                archive.writestr("scripts/example.pyc", b"bytecode")

            with self.assertRaisesRegex(ValueError, "ZIP_STORED"):
                list_zip_members(package)

            with self.assertRaisesRegex(ValueError, "ZIP_STORED"):
                extract_zip_members(
                    package, Path(temporary) / "res",
                    ["scripts/example.pyc"])

    def test_preflight_prevents_partial_export_on_collision(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            package = base / "scripts.pkg"
            destination = base / "res"
            (destination / "scripts").mkdir(parents=True)
            (destination / "scripts" / "existing.xml").write_bytes(b"keep")
            with zipfile.ZipFile(str(package), "w") as archive:
                archive.writestr("scripts/new.xml", b"new")
                archive.writestr("scripts/existing.xml", b"replace")

            with self.assertRaises(FileExistsError):
                extract_zip_members(
                    package, destination,
                    ["scripts/new.xml", "scripts/existing.xml"])

            self.assertFalse((destination / "scripts" / "new.xml").exists())
            self.assertEqual(
                (destination / "scripts" / "existing.xml").read_bytes(),
                b"keep")

    def test_packed_section_xml_replaces_export_and_removes_sibling(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "res"
            source = root / "scripts" / "entities.xml"
            source.parent.mkdir(parents=True)
            original = packed_section_fixture()
            source.write_bytes(original)

            decoded = decode_packed_section_bytes(original)
            self.assertIsNotNone(decoded)

            result = decode_packed_resource(source, root)
            output = root / "scripts" / "entities_dec.xml"
            self.assertTrue(result["decoded"])
            self.assertTrue(result["replaced_exported_xml"])
            from include.resource_workspace import _format_xml_four_spaces
            self.assertEqual(source.read_bytes(), _format_xml_four_spaces(decoded))
            self.assertFalse(output.exists())
            self.assertEqual(result["path"], str(source.resolve()))
            self.assertEqual(
                source.read_text(encoding="utf-8").split("<child>", 1)[1]
                .split("</child>", 1)[0],
                "abc")

            rows = [json.loads(line) for line in (
                root / "_source_manifest.jsonl").read_text(
                    encoding="utf-8").splitlines()]
            self.assertEqual(rows[-1]["source_project_path"],
                             "scripts/entities.xml")
            self.assertEqual(rows[-1]["decoded_project_path"],
                             "scripts/entities.xml")
            self.assertTrue(rows[-1]["in_place_replacement"])
            self.assertTrue(rows[-1]["temporary_dec_file_removed"])

    def test_packed_section_def_replaces_export_in_place(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "res"
            source = root / "scripts" / "Account.def"
            source.parent.mkdir(parents=True)
            original = packed_section_fixture()
            source.write_bytes(original)

            decoded = decode_packed_section_bytes(original)
            self.assertIsNotNone(decoded)

            result = decode_packed_resource(source, root)
            output = root / "scripts" / "Account_dec.def"
            self.assertTrue(result["decoded"])
            self.assertTrue(result["replaced_source"])
            self.assertFalse(result["replaced_exported_xml"])
            self.assertEqual(source.read_bytes(), decoded)
            self.assertFalse(output.exists())
            self.assertIsNone(result["temporary_dec_path"])
            self.assertEqual(result["path"], str(source.resolve()))

            rows = [json.loads(line) for line in (
                root / "_source_manifest.jsonl").read_text(
                    encoding="utf-8").splitlines()]
            self.assertEqual(rows[-1]["source_project_path"],
                             "scripts/Account.def")
            self.assertEqual(rows[-1]["decoded_project_path"],
                             "scripts/Account.def")
            self.assertTrue(rows[-1]["in_place_replacement"])
            self.assertTrue(rows[-1]["temporary_dec_file_removed"])

    def test_invalid_def_is_not_modified(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "res"
            root.mkdir()
            source = root / "invalid.def"
            original = b"not a PackedSection definition"
            source.write_bytes(original)

            result = decode_packed_resource(source, root)

            self.assertFalse(result["decoded"])
            self.assertEqual(result["reason"], "not_packed_section")
            self.assertEqual(source.read_bytes(), original)
            self.assertEqual(
                sorted(item.name for item in root.iterdir()),
                ["invalid.def"])

    def test_packed_xml_is_formatted_with_four_space_indentation(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "res"
            source = root / "nested.xml"
            root.mkdir()
            source.write_bytes(packed_section_fixture())

            decode_packed_resource(source, root)
            content = source.read_text(encoding="utf-8")
            self.assertIn(
                '<root>\n    <child>abc</child>\n</root>', content)

    def test_xml_formatter_rejects_unsupported_mixed_text_and_preserves_xml_space(self):
        from include.resource_workspace import _format_xml_four_spaces

        mixed = b'<root>before <b>bold</b> after</root>'
        with self.assertRaisesRegex(ValueError, "Text after a child section"):
            _format_xml_four_spaces(mixed)

        preserved = (b'<root xml:space="preserve"><a><b>text</b></a>'
                     b'</root>')
        formatted_preserved = _format_xml_four_spaces(preserved)
        self.assertNotIn(b'\n', formatted_preserved)

    def test_xml_formatter_rejects_text_between_structural_children(self):
        from include.resource_workspace import _format_xml_four_spaces

        with self.assertRaisesRegex(ValueError, "Text between child sections"):
            _format_xml_four_spaces(
                b'<root><first />meaningful text<second /></root>')

    def test_stale_decoded_sibling_is_removed_after_in_place_decode(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "res"
            source = root / "scripts" / "entities.xml"
            decoded = root / "scripts" / "entities_dec.xml"
            source.parent.mkdir(parents=True)
            source.write_bytes(packed_section_fixture())
            decoded.write_bytes(b"previous-result")

            result = decode_packed_resource(source, root)

            self.assertTrue(result["decoded"])
            self.assertFalse(decoded.exists())
            self.assertTrue(result["replaced_source"])
            self.assertTrue(result["stale_decoded_sibling_removed"])

    def test_invalid_decoded_xml_keeps_exported_file_unchanged(self):
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "res"
            source = root / "scripts" / "entities.xml"
            source.parent.mkdir(parents=True)
            original = packed_section_fixture()
            source.write_bytes(original)

            with patch("include.resource_workspace.decode_packed_section_bytes",
                       return_value=b"<root>"):
                with self.assertRaises(Exception):
                    decode_packed_resource(source, root, overwrite=True)

            self.assertEqual(source.read_bytes(), original)
            self.assertFalse((source.parent / "entities_dec.xml").exists())
            self.assertFalse((root / "_source_manifest.jsonl").exists())

    def test_pyc_decompilation_uses_uncompyle6_and_preserves_bytecode(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "res"
            source = root / "scripts" / "example.pyc"
            source.parent.mkdir(parents=True)
            original = b"python27-bytecode-fixture"
            source.write_bytes(original)

            fake_module = types.ModuleType("uncompyle6")

            def fake_decompile_file(filename, output):
                self.assertEqual(filename, str(source.resolve()))
                output.write("# Decompiled fixture\ndef example():\n    return 42\nreturn\n")

            fake_module.decompile_file = fake_decompile_file
            previous = sys.modules.get("uncompyle6")
            sys.modules["uncompyle6"] = fake_module
            try:
                result = decompile_pyc_resource(source, root)
            finally:
                if previous is None:
                    sys.modules.pop("uncompyle6", None)
                else:
                    sys.modules["uncompyle6"] = previous

            output = root / "scripts" / "example.py"
            self.assertTrue(result["decompiled"])
            self.assertEqual(source.read_bytes(), original)
            recovered = output.read_text(encoding="utf-8")
            self.assertIn("def example():", recovered)
            self.assertIn("    return 42", recovered)
            self.assertNotRegex(recovered, r"(?m)^return\s*$")
            self.assertTrue(result["python27_compatible"])
            self.assertTrue(result["module_level_return_removed"])
            rows = [json.loads(line) for line in (
                root / "_source_manifest.jsonl").read_text(
                    encoding="utf-8").splitlines()]
            self.assertEqual(rows[-1]["source_project_path"],
                             "scripts/example.pyc")
            self.assertEqual(rows[-1]["decompiled_project_path"],
                             "scripts/example.py")
            self.assertEqual(rows[-1]["decompiler"], "uncompyle6")
            self.assertTrue(rows[-1]["decompilation_valid"])
            self.assertTrue(rows[-1]["python27_compatible"])

    def test_pyc_decompilation_does_not_overwrite_existing_py(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "res"
            source = root / "example.pyc"
            output = root / "example.py"
            root.mkdir()
            source.write_bytes(b"bytecode")
            output.write_bytes(b"keep this")

            with self.assertRaises(FileExistsError):
                decompile_pyc_resource(source, root)

            self.assertEqual(output.read_bytes(), b"keep this")

    def test_only_final_unindented_module_return_is_removed(self):
        source = ("def f():\n    return 1\nclass C(object):\n"
                  "    def m(self):\n        return 2\nreturn\n")
        normalized, removed = normalize_decompiled_python27_source(source)
        self.assertTrue(removed)
        self.assertIn("    return 1", normalized)
        self.assertIn("        return 2", normalized)
        self.assertNotRegex(normalized, r"(?m)^return\s*$")
        self.assertTrue(validate_python27_source(normalized)["valid"])

    def test_python27_grammar_accepts_python2_print_statement(self):
        result = validate_python27_source(r"print 'legacy client\n'")
        self.assertTrue(result["valid"], result["error"])

    def test_package_source_manifest_label_is_portable(self):
        self.assertEqual(_portable_package_source(
            r"D:\\Denis\\World_of_Tanks_EU\res\\packages\scripts.pkg"),
            "client:res/packages/scripts.pkg")
        self.assertEqual(_portable_package_source(r"E:\\temp\sample.pkg"),
                         "external-package:sample.pkg")

    def test_model_and_visual_processed_use_lossless_typed_json_sidecars(self):
        from include.resource_workspace import encode_packed_metadata_resource

        for extension in (".model", ".visual_processed"):
            with self.subTest(extension=extension):
                with tempfile.TemporaryDirectory() as temporary:
                    root = Path(temporary) / "res"
                    root.mkdir()
                    source = root / ("sample" + extension)
                    original = packed_section_fixture()
                    source.write_bytes(original)

                    result = decode_packed_resource(source, root)
                    sidecar = root / (source.name + ".packed.json")

                    self.assertTrue(result["decoded"])
                    self.assertFalse(result["replaced_source"])
                    self.assertEqual(source.read_bytes(), original)
                    self.assertTrue(sidecar.is_file())
                    repacked = encode_packed_metadata_resource(
                        sidecar, overwrite=True)
                    self.assertTrue(repacked["encoded"])
                    self.assertEqual(source.read_bytes(), original)
                    self.assertFalse(list(root.glob(".wot_resource_json_*.tmp")))

    def test_visual_uses_lossless_text_json_sidecar(self):
        from include.resource_workspace import encode_packed_metadata_resource

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "res"
            root.mkdir()
            source = root / "sample.visual"
            original = b"\xef\xbb\xbf<visual>\r\n  <name>Tank</name>\r\n</visual>"
            source.write_bytes(original)

            result = decode_packed_resource(source, root)
            sidecar = root / "sample.visual.packed.json"

            self.assertTrue(result["decoded"])
            self.assertTrue(result["visual_text_json"])
            self.assertFalse(result["replaced_source"])
            self.assertEqual(source.read_bytes(), original)
            self.assertTrue(sidecar.is_file())
            repacked = encode_packed_metadata_resource(sidecar, overwrite=True)
            self.assertTrue(repacked["encoded"])
            self.assertEqual(source.read_bytes(), original)

    def test_failed_model_decode_preserves_original_bytes(self):
        from unittest.mock import patch

        for extension in (".model", ".visual_processed"):
            with self.subTest(extension=extension):
                with tempfile.TemporaryDirectory() as temporary:
                    root = Path(temporary) / "res"
                    root.mkdir()
                    source = root / ("broken" + extension)
                    original = b"not a PackedSection"
                    source.write_bytes(original)

                    with patch(
                            "include.resource_workspace.decode_packed_section_typed",
                            side_effect=ValueError("invalid PackedSection")):
                        with self.assertRaisesRegex(ValueError, "invalid PackedSection"):
                            decode_packed_resource(source, root, overwrite=True)

                    self.assertEqual(source.read_bytes(), original)
                    self.assertFalse(
                        (root / (source.name + ".packed.json")).exists())
                    self.assertFalse(list(root.glob(".wot_resource_json_*.tmp")))

    def test_atomic_replace_failure_preserves_original_resource(self):
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "res"
            root.mkdir()
            source = root / "sample.visual"
            original = b"<visual><name>Tank</name></visual>"
            source.write_bytes(original)

            with patch(
                    "include.resource_workspace.os.replace",
                    side_effect=OSError("simulated replace failure")):
                with self.assertRaisesRegex(OSError, "simulated replace failure"):
                    decode_packed_resource(source, root, overwrite=True)

            self.assertEqual(source.read_bytes(), original)
            self.assertFalse(list(root.glob(".wot_resource_json_*.tmp")))
            self.assertFalse((root / "sample.visual.packed.json").exists())
            self.assertFalse((root / "_source_manifest.jsonl").exists())

    def test_non_packed_file_is_left_unchanged(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "res"
            source = root / "plain.xml"
            root.mkdir()
            source.write_bytes(b"<root />")

            result = decode_packed_resource(source, root)

            self.assertFalse(result["decoded"])
            self.assertEqual(source.read_bytes(), b"<root />")
            self.assertFalse((root / "plain_dec.xml").exists())

    def test_packed_section_rejects_encrypted_empty_node_value_type(self):
        packed = (
            struct.pack("<I", 0x62A14E45) + bytes((0,)) + bytes((0,)) +
            struct.pack("<HI", 0, 0x60000000)
        )
        with self.assertRaisesRegex(ValueError, "invalid node value type"):
            decode_packed_section_bytes(packed)

    def test_packed_section_namespace_declaration_is_emitted_as_attribute(self):
        magic = struct.pack("<I", 0x62A14E45)
        string_table = b"xmlns:xmlref\x00child\x00\x00"
        namespace_value = b"http://bwt/xmlref"
        child_value = b"value"
        payload_size = len(namespace_value) + len(child_value)
        root_header = struct.pack("<HI", 2, 0)
        records = (
            struct.pack("<HI", 0, 0x10000000 | len(namespace_value)) +
            struct.pack("<HI", 1, 0x10000000 | payload_size)
        )
        packed = (magic + b"\x00" + string_table + root_header + records +
                  namespace_value + child_value)

        decoded = decode_packed_section_bytes(packed)
        self.assertIn(b'xmlns:xmlref="http://bwt/xmlref"', decoded)
        self.assertNotIn(b"<xmlns:xmlref>", decoded)
        import xml.etree.ElementTree as ET
        root = ET.fromstring(decoded)
        self.assertEqual(root.find("child").text, "value")

        # The namespace declaration must survive the complete XML formatting
        # path as well as the initial PackedSection decode.
        from include.resource_workspace import _format_xml_four_spaces
        formatted = _format_xml_four_spaces(decoded)
        formatted_root = ET.fromstring(formatted)
        self.assertEqual(formatted_root.find("child").text, "value")
        self.assertIn(b'xmlns:xmlref="http://bwt/xmlref"', formatted)
        self.assertNotIn(b"<xmlns:xmlref>", formatted)

    def test_xml_formatter_matches_bigworld_mixed_content_layout(self):
        from include.resource_workspace import _format_xml_four_spaces
        source = (
            b'<root><scene>DefaultScene<post-effects><clear-scene />'
            b'<invoke-gui-cmd>ShowMarathonPage</invoke-gui-cmd>'
            b'<refuse-training /></post-effects><runtime-effects />'
            b'<gui-items /></scene></root>'
        )
        formatted = _format_xml_four_spaces(source).decode("utf-8")
        expected = (
            "<root>\n"
            "    <scene>DefaultScene<post-effects>\n"
            "            <clear-scene />\n"
            "            <invoke-gui-cmd>ShowMarathonPage</invoke-gui-cmd>\n"
            "            <refuse-training />\n"
            "        </post-effects><runtime-effects /><gui-items /></scene>\n"
            "</root>"
        )
        self.assertEqual(formatted, expected)
        self.assertFalse(formatted.startswith("<?xml"))

    def test_bigworld_mixed_scalar_and_repeated_children_stay_compact(self):
        from include.resource_workspace import _format_xml_four_spaces

        source = (
            b'<item>1531<count>2</count><count>3</count></item>'
        )
        formatted = _format_xml_four_spaces(source)
        self.assertEqual(
            formatted,
            b'<item>1531<count>2</count><count>3</count></item>')
        import xml.etree.ElementTree as ET
        item = ET.fromstring(formatted)
        self.assertEqual(item.text, "1531")
        self.assertEqual([child.tag for child in item], ["count", "count"])
        self.assertEqual([child.text for child in item], ["2", "3"])

    def test_xml_formatter_preserves_namespace_prefixes(self):
        from include.resource_workspace import _format_xml_four_spaces
        source = (
            b'<root xmlns:xmlref="http://bwt/xmlref">'
            b'<item xmlref:ref="value" /></root>'
        )
        formatted = _format_xml_four_spaces(source)
        self.assertIn(b'xmlns:xmlref="http://bwt/xmlref"', formatted)
        self.assertIn(b'xmlref:ref="value"', formatted)

        unused = _format_xml_four_spaces(
            b'<root xmlns:xmlref="http://bwt/xmlref"><item /></root>')
        self.assertIn(b'xmlns:xmlref="http://bwt/xmlref"', unused)

    def test_xml_formatter_keeps_empty_root_compact(self):
        from include.resource_workspace import _format_xml_four_spaces
        self.assertEqual(_format_xml_four_spaces(b"<root></root>"), b"<root />")
        self.assertEqual(_format_xml_four_spaces(b"<root />"), b"<root />")

    def test_encode_packed_resource_writes_sibling_and_keeps_xml_source(self):
        from include.resource_workspace import (
            encode_packed_resource, decode_packed_section_bytes)

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "sample.xml"
            destination = root / "sample.xml.packed"
            original = b'<root><item>1531<count>2</count></item></root>'
            source.write_bytes(original)

            result = encode_packed_resource(source, destination)

            self.assertTrue(result["encoded"])
            self.assertTrue(result["roundtrip_validated"])
            self.assertEqual(source.read_bytes(), original)
            packed = destination.read_bytes()
            self.assertEqual(struct.unpack("<I", packed[:4])[0], 0x62A14E45)
            decoded = ET.fromstring(decode_packed_section_bytes(packed, "root"))
            self.assertEqual(decoded.find("item").text, "1531")
            self.assertEqual(decoded.find("item/count").text, "2")

    def test_raw_metadata_codec_detects_legacy_ih_layout_and_preserves_trailing_bytes(self):
        import struct
        from include.resource_workspace import (
            decode_packed_section_metadata, encode_packed_section_metadata)

        magic = struct.pack("<I", 0x62A14E45)
        string_table = b"child\x00\x00"
        root_header = struct.pack("<HI", 1, 0)
        # Legacy IH record order: uint32 descriptor, then uint16 name index.
        child_record = struct.pack("<IH", 0x10000003, 0)
        trailing = b"\x91\x00\xfe"
        packed = (magic + b"\x00" + string_table + root_header +
                  child_record + b"abc" + trailing)

        metadata = decode_packed_section_metadata(packed)
        self.assertEqual(metadata["record_layout"], "IH")
        self.assertEqual(
            __import__("base64").b64decode(metadata["trailing_b64"]), trailing)
        self.assertEqual(encode_packed_section_metadata(metadata), packed)

    def test_legacy_typed_model_and_visual_processed_codecs_roundtrip(self):
        from include.resource_workspace import (
            decode_packed_section_typed, encode_packed_section_typed)

        original = packed_section_fixture()
        for extension in (".model", ".visual_processed"):
            with self.subTest(extension=extension):
                document = decode_packed_section_typed(original, extension)
                self.assertEqual(document["resource_extension"], extension)
                encoded, warnings = encode_packed_section_typed(document, extension)
                self.assertEqual(encoded, original)
                self.assertEqual(warnings, [])

    def test_legacy_typed_codec_preserves_ih_layout_and_trailing_bytes(self):
        from include.resource_workspace import (
            decode_packed_section_typed, encode_packed_section_typed)

        magic = struct.pack("<I", 0x62A14E45)
        string_table = b"child\x00\x00"
        root_header = struct.pack("<HI", 1, 0)
        child_record = struct.pack("<IH", 0x10000003, 0)
        trailing = b"\x91\x00\xfe"
        original = (magic + b"\x00" + string_table + root_header +
                    child_record + b"abc" + trailing)
        document = decode_packed_section_typed(original, ".model")
        self.assertEqual(document["record_layout"], "IH")
        encoded, _ = encode_packed_section_typed(document, ".model")
        self.assertEqual(encoded, original)

    def test_visual_text_codec_is_byte_exact_and_preserves_encoding(self):
        from include.resource_workspace import (
            decode_visual_text_bytes, encode_visual_text_document)

        original = b"\xef\xbb\xbf<visual>\r\n  <name>Tank</name>\r\n</visual>"
        document = decode_visual_text_bytes(original)
        self.assertTrue(document["xml_valid"])
        self.assertTrue(document["had_utf8_bom"])
        self.assertEqual(encode_visual_text_document(document), original)
        document["text"] = document["text"].replace("Tank", "Vehicle")
        self.assertEqual(
            encode_visual_text_document(document),
            b"\xef\xbb\xbf<visual>\r\n  <name>Vehicle</name>\r\n</visual>")

    def test_raw_metadata_codec_is_bit_exact_and_preserves_duplicate_names(self):
        from include.resource_workspace import (
            decode_packed_section_metadata, encode_packed_section_metadata)

        names = b"same" + bytes((0,)) + b"same" + bytes((0, 0))
        root_header = struct.pack("<HI", 2, 0)
        records = (
            struct.pack("<HI", 0, 0x10000001) +
            struct.pack("<HI", 1, 0x10000002)
        )
        packed = (struct.pack("<I", 0x62A14E45) + bytes((0,)) +
                  names + root_header + records + b"ab")
        metadata = decode_packed_section_metadata(packed)
        self.assertEqual(metadata["string_table"], ["same", "same"])
        self.assertEqual(
            [item["name_index"] for item in metadata["root"]["children"]],
            [0, 1])
        self.assertEqual(encode_packed_section_metadata(metadata), packed)

    def test_raw_metadata_codec_streams_to_binary_writer(self):
        from include.resource_workspace import (
            decode_packed_section_metadata, encode_packed_section_metadata_to)

        packed = packed_section_fixture()
        metadata = decode_packed_section_metadata(packed)
        output = io.BytesIO()
        written = encode_packed_section_metadata_to(metadata, output)
        self.assertEqual(written, len(packed))
        self.assertEqual(output.getvalue(), packed)

    def test_raw_metadata_codec_preserves_all_scalar_type_payload_bytes(self):
        from include.resource_workspace import (
            decode_packed_section_metadata, encode_packed_section_metadata)

        names = b"".join(
            name.encode("ascii") + bytes((0,))
            for name in ("zero", "small", "flag", "encrypted")) + bytes((0,))
        records = b"".join((
            struct.pack("<HI", 0, 0x20000000),
            struct.pack("<HI", 1, 0x20000001),
            struct.pack("<HI", 2, 0x40000001),
            struct.pack("<HI", 3, 0x60000003),
        ))
        packed = (struct.pack("<I", 0x62A14E45) + bytes((0,)) + names +
                  struct.pack("<HI", 4, 0) + records +
                  bytes((7,)) + b"ab")
        metadata = decode_packed_section_metadata(packed)
        self.assertEqual(encode_packed_section_metadata(metadata), packed)

    def test_raw_metadata_rejects_truncated_and_invalid_offsets(self):
        from include.resource_workspace import decode_packed_section_metadata

        packed = (struct.pack("<I", 0x62A14E45) + bytes((0, 0)) +
                  struct.pack("<HI", 0, 0x10000020))
        with self.assertRaisesRegex(ValueError, "boundary"):
            decode_packed_section_metadata(packed)

    def test_exact_metadata_sidecar_exports_and_repacks_original_bytes(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "vehicle.xml"
            source.write_bytes(packed_section_fixture())

            result = export_packed_metadata_resource(source)
            self.assertTrue(result["exported"])
            metadata_path = root / "vehicle.xml.packed.json"
            self.assertTrue(metadata_path.is_file())

            repacked = encode_packed_metadata_resource(
                metadata_path, overwrite=True)
            self.assertTrue(repacked["encoded"])
            self.assertEqual(source.read_bytes(), packed_section_fixture())

    def test_exact_metadata_export_skips_plain_xml(self):
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "plain.xml"
            source.write_bytes(b"<root />")
            result = export_packed_metadata_resource(source)
            self.assertFalse(result["exported"])
            self.assertEqual(result["reason"], "not_packed_section")
            self.assertFalse((source.parent / "plain.xml.packed.json").exists())

    def test_packed_encoder_supports_scalar_plus_children_and_repeated_tags(self):
        from include.resource_workspace import (
            encode_packed_section_bytes, decode_packed_section_bytes)
        source = (
            b'<root><item>1531<count>2</count><count>3</count></item>'
            b'<consume>100<force /></consume><code>  x = 1\n</code></root>')
        packed = encode_packed_section_bytes(source)
        decoded = decode_packed_section_bytes(packed)
        root = ET.fromstring(decoded)
        item = root.find("item")
        self.assertEqual(item.text, "1531")
        self.assertEqual([node.text for node in item.findall("count")], ["2", "3"])
        self.assertEqual(root.find("consume").text, "100")
        self.assertEqual(root.find("code").text, "  x = 1\n")

    def test_packed_encoder_keeps_noncanonical_numeric_strings_as_strings(self):
        from include.resource_workspace import (
            encode_packed_section_bytes, decode_packed_section_bytes)
        source = b'<root><code>001</code><value> true </value></root>'
        decoded = decode_packed_section_bytes(encode_packed_section_bytes(source))
        root = ET.fromstring(decoded)
        self.assertEqual(root.find("code").text, "001")
        self.assertEqual(root.find("value").text, " true ")

    def test_packed_encoder_preserves_namespace_declarations(self):
        from include.resource_workspace import (
            encode_packed_section_bytes, decode_packed_section_bytes)
        source = (b'<root xmlns:xmlref="http://bwt/xmlref">'
                  b'<item /></root>')
        decoded = decode_packed_section_bytes(encode_packed_section_bytes(source))
        self.assertIn(b'xmlns:xmlref="http://bwt/xmlref"', decoded)
        ET.fromstring(decoded)

    def test_xml_formatter_rejects_mismatched_tags(self):
        from include.resource_workspace import _format_xml_four_spaces
        with self.assertRaises(Exception):
            _format_xml_four_spaces(b"<root><scene></root>")


if __name__ == "__main__":
    unittest.main()
