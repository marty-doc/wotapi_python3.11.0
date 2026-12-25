import base64
import io
import os
import struct
import tempfile
import unittest

from include.PackedSection_codec import (
    MAGIC_BYTES, PackedNode, PackedSectionCodec, PackedSectionDocument,
    PackedSectionFormatError, TYPE_DATA_SECTION, TYPE_STRING,
    TYPE_BOOL, TYPE_INT, TYPE_FLOAT, TYPE_ENCRYPTED_BLOB, TYPE_BLOB,
    BIGWORLD_2_0_1_PROFILE, BIGWORLD_2_0_1_SHIPPED_PROFILE,
    WOT_CLIENT_PROFILE, WOT_14_4_1_PROFILE, WOT_U16_COMPAT_PROFILE,
    LEGACY_IH_COMPAT_PROFILE,
    decode_scalar, encode_scalar, decode_integer_cast, decode_matrix34,
    encode_matrix34, decrypt_encrypted_blob, encrypt_encrypted_blob,
    scalar_to_text, scalar_from_text, infer_scalar_from_text,
)
from include.model_worker import ModelWorker
from include.visual_worker import VisualWorker
from include.visual_processed_worker import VisualProcessedWorker
from include.xml_worker import XMLWorker


def _node(own_type=0, own=b"", children=(), layout="HI"):
    records, payloads = [], [own]
    end = len(own)
    for name_index, child_type, payload in children:
        end += len(payload)
        descriptor = (child_type << 28) | end
        records.append(
            struct.pack("<HI", name_index, descriptor) if layout == "HI"
            else struct.pack("<IH", descriptor, name_index))
        payloads.append(payload)
    return (struct.pack("<hI", len(children), (own_type << 28) | len(own)) +
            b"".join(records) + b"".join(payloads))


def packed_fixture(layout="HI", trailing=b""):
    nested = _node(2, b"\x07", [(3, 6, b"\x00encrypted")], layout)
    root = _node(1, b"root-value", [
        (0, 1, b"first"),
        (1, 9, b"\xff\x00unknown"),
        (2, 0, nested),
    ], layout)
    # Duplicate string-table entries are intentional: both duplicate-name
    # children refer to different original indices.
    table = b"duplicate\x00duplicate\x00nested\x00leaf\x00\x00"
    return MAGIC_BYTES + b"\x00" + table + root + trailing


WOT_CYLINDER_MODEL_B64 = (
    "RU6hYgBtYXgAbWluAG5vZGVsZXNzVmlzdWFsAHZpc2liaWxpdHlCb3gAAAIA"
    "AAAAEAIAGwAAEAMAQQAAAG9iamVjdHMvbWlzYy9iYm94L2N5bGluZGVyMQIA"
    "AAAAEAEADwAAEAAAFAAAEC0xIC0wLjAwMDAwMCAtMTEgMSAx"
)


WOT_CYLINDER_VISUAL_PROCESSED_B64 = (
    "RU6hYgBib3VuZGluZ0JveABjb2xsaXNpb25GbGFncwBnZW9tZXRyeQBnZW9t"
    "ZXRyeVNpemUAZ3JvdXBPcmlnaW4AaWRlbnRpZmllcgBtYXRlcmlhbABtYXRl"
    "cmlhbEtpbmQAbWF4AG1pbgBub2RlAHByaW1pdGl2ZQBwcmltaXRpdmVHcm91"
    "cAByZW5kZXJTZXQAdHJhbnNmb3JtAHRyZWF0QXNXb3JsZFNwYWNlT2JqZWN0"
    "AHZlcnRpY2VzAAAEAAAAABAKAEwAAAANANAAAAAAAPoAAAADAPwAACACAAAA"
    "ABAFAAoAABAOADoAADBTY2VuZSBSb290AACAPwAAAAAAAAAAAAAAAAAAgD8A"
    "AAAAAAAAAAAAAAAAAIA/AAAAAAAAAAAAAAAAAwAAAAAQDwAAAABACgAKAAAQ"
    "AgBsAAAAU2NlbmUgUm9vdAMAAAAAEBAABgAAUAsADQAAEAwASgAAAL3q7YnH"
    "rGluZGljZXMCAAAAACAGAB8AAAAEACsAADADAAAAABAFAAUAABABAAcAACAH"
    "AAcAACBzX25kMIMAAAAAAAAAAD8AAAAAAgAAAAAQCQAMAAAwCAAYAAAwAACA"
    "vwAAAIAAAIC/AACAPwAAgD8AAIA/gAc="
)
WOT_SPHERE_MODEL_B64 = (
    "RU6hYgBtYXgAbWluAG5vZGVsZXNzVmlzdWFsAHZpc2liaWxpdHlCb3gAAAIA"
    "AAAAEAIAGQAAEAMAOAAAAG9iamVjdHMvbWlzYy9iYm94L3NwaGVyZTECAAAA"
    "ABABAAgAABAAAA0AABAtMSAtMSAtMTEgMSAx"
)
WOT_SPHERE_VISUAL_PROCESSED_B64 = (
    "RU6hYgBCb29sAEludABUZXh0dXJlAGJvdW5kaW5nQm94AGNvbGxpc2lvbkZs"
    "YWdzAGZ4AGdlb21ldHJ5AGdlb21ldHJ5U2l6ZQBncm91cE9yaWdpbgBpZGVu"
    "dGlmaWVyAG1hdGVyaWFsAG1hdGVyaWFsS2luZABtYXgAbWluAG5vZGUAcHJp"
    "bWl0aXZlAHByaW1pdGl2ZUdyb3VwAHByb3BlcnR5AHJlbmRlclNldAB0cmFu"
    "c2Zvcm0AdHJlYXRBc1dvcmxkU3BhY2VPYmplY3QAdmVydGljZXMAAAQAAAAA"
    "EA4ATAAAABIAlgEAAAMAwAEAAAcAwgEAIAIAAAAAEAkACgAAEBMAOgAAMFNj"
    "ZW5lIFJvb3QAAIA/AAAAAAAAAAAAAAAAAACAPwAAAAAAAAAAAAAAAAAAgD8A"
    "AAAAAAAAAAAAAAADAAAAABAUAAAAAEAOAAoAABAGADIBAABTY2VuZSBSb290"
    "AwAAAAAQFQAGAABQDwANAAAQEAAQAQAAverticesaW5kaWNlcwIAAAAAIAoA"
    "5QAAAAgA8QAAMAgAAAAAEAkABQAAEAQABQAAIAsABQAAIAUAKwAAEBEARQAA"
    "ABEAXQAAABEAeAAAABEArwAAAHNfbmQwc2hhZGVycy9zdGRfZWZmZWN0cy9s"
    "aWdodG9ubHlfYWxwaGEuZngBAA4AABABAA4AACBhbHBoYVJlZmVyZW5jZQEA"
    "CwAAEAAADAAAQGRvdWJsZVNpZGVkAQEADwAAEAAADwAAQGFscGhhVGVzdEVu"
    "YWJsZQEACgAAEAIAKwAAEGRpZmZ1c2VNYXBvYmplY3RzL21pc2MvaGFsZl90"
    "cmFuc3BhcmVudC5kZHMAAAAAAAAAAAAAAAACAAAAABANAAwAADAMABgAADAA"
    "AIC/AACAvwAAgL8AAIA/AACAPwAAgD/AEQ=="
)


class PackedSectionCodecTests(unittest.TestCase):
    def setUp(self):
        self.codec = PackedSectionCodec()

    def test_detect_and_inspect(self):
        data = packed_fixture()
        self.assertTrue(self.codec.detect(data))
        self.assertTrue(self.codec.inspect(data)["supported_version"])
        self.assertFalse(self.codec.detect(b"not packed"))

    def test_lossless_roundtrip_preserves_duplicate_names_unknown_types_and_tail(self):
        data = packed_fixture(trailing=b"tail-bytes")
        document = self.codec.decode(data)
        self.assertEqual(document.record_layout, "HI")
        duplicates = document.root.find_children("duplicate")
        self.assertEqual(len(duplicates), 2)
        self.assertEqual(duplicates[0].raw_data, b"first")
        self.assertEqual(duplicates[1].data_type, 9)
        self.assertEqual(duplicates[1].raw_data, b"\xff\x00unknown")
        self.assertEqual(document.trailing_data, b"tail-bytes")
        self.assertEqual(self.codec.encode(document), data)

    def test_json_metadata_roundtrip_is_byte_identical(self):
        data = packed_fixture(trailing=b"tail")
        document = self.codec.decode(data)
        restored = PackedSectionDocument.from_dict(document.to_dict())
        self.assertEqual(self.codec.encode(restored), data)

    def test_edit_appends_new_string_without_changing_existing_raw_values(self):
        document = self.codec.decode(packed_fixture())
        document.root.add_child(PackedNode(
            name="added", node_kind="value", data_type=TYPE_STRING,
            raw_data=b"new-value"))
        rebuilt = self.codec.encode(document)
        parsed = self.codec.decode(rebuilt)
        self.assertEqual(parsed.root.children[-1].name, "added")
        self.assertEqual(parsed.root.children[-1].raw_data, b"new-value")
        self.assertEqual(parsed.root.children[0].raw_data, b"first")

    def test_canonical_rebuild_deduplicates_string_table(self):
        document = self.codec.decode(packed_fixture())
        rebuilt = self.codec.encode(document, mode="canonical")
        parsed = self.codec.decode(rebuilt)
        self.assertEqual(parsed.record_layout, "HI")
        self.assertEqual(parsed.string_table, ["duplicate", "leaf", "nested"])
        self.assertEqual([x.name for x in parsed.root.children],
                         ["duplicate", "duplicate", "nested"])

    def test_ih_layout_is_supported_as_compatibility_fallback(self):
        data = packed_fixture(layout="IH")
        document = self.codec.decode(data)
        self.assertEqual(document.record_layout, "IH")
        self.assertEqual(self.codec.encode(document), data)

    def test_explicit_target_layout_forces_rebuild(self):
        document = self.codec.decode(packed_fixture())
        rebuilt = self.codec.encode(document, target_layout="IH")
        self.assertNotEqual(rebuilt, document.original_bytes)
        parsed = self.codec.decode(rebuilt, layout="IH")
        self.assertEqual(parsed.record_layout, "IH")
        self.assertEqual(parsed.root.children[0].raw_data, b"first")

    def test_negative_signed_child_count_is_rejected(self):
        data = MAGIC_BYTES + b"\x00\x00" + struct.pack("<hI", -1, 0)
        with self.assertRaises(PackedSectionFormatError):
            self.codec.decode(data)

    def test_negative_signed_child_key_index_is_rejected(self):
        descriptor = (TYPE_STRING << 28) | 1
        root = (struct.pack("<hI", 1, 0) +
                struct.pack("<hI", -1, descriptor) + b"x")
        data = MAGIC_BYTES + b"\x00" + b"name\x00\x00" + root
        with self.assertRaises(PackedSectionFormatError):
            self.codec.decode(data)

    def test_unsigned_32768_key_index_is_rejected_as_negative_int16(self):
        descriptor = (TYPE_STRING << 28) | 1
        root = (struct.pack("<hI", 1, 0) +
                struct.pack("<HI", 32768, descriptor) + b"x")
        data = MAGIC_BYTES + b"\x00" + b"name\x00\x00" + root
        with self.assertRaises(PackedSectionFormatError):
            self.codec.decode(data)

    def test_signed_key_index_upper_boundary_is_accepted(self):
        descriptor = (TYPE_STRING << 28) | 1
        root = (struct.pack("<hI", 1, 0) +
                struct.pack("<hI", 32767, descriptor) + b"x")
        table = b"name\x00" * 32768 + b"\x00"
        data = MAGIC_BYTES + b"\x00" + table + root
        document = self.codec.decode(data, layout="HI")
        self.assertEqual(document.root.children[0].name_index, 32767)
        self.assertEqual(self.codec.encode(document), data)
        rebuilt = self.codec.encode(document, target_layout="IH")
        restored = self.codec.decode(rebuilt, layout="IH")
        self.assertEqual(restored.root.children[0].name_index, 32767)
        self.assertEqual(restored.root.children[0].name, "name")

    def test_invalid_utf8_string_table_is_lossless(self):
        descriptor = (TYPE_STRING << 28) | 1
        root = (struct.pack("<hI", 1, 0) +
                struct.pack("<hI", 0, descriptor) + b"x")
        data = MAGIC_BYTES + b"\x00" + b"\xffname\x00\x00" + root
        document = self.codec.decode(data)
        self.assertEqual(self.codec.encode(document), data)

    def test_encoder_rejects_scalar_root_and_scalar_data_section_child(self):
        scalar_root = PackedSectionDocument(
            version=0, string_table=[], root=PackedNode(
                node_kind="value", data_type=TYPE_STRING, raw_data=b"root"))
        with self.assertRaises(PackedSectionFormatError):
            self.codec.encode(scalar_root)

        invalid_child = PackedSectionDocument(
            version=0, string_table=["child"], root=PackedNode(children=[
                PackedNode(name="child", name_index=0, node_kind="value",
                           data_type=TYPE_DATA_SECTION, raw_data=b"")]))
        with self.assertRaises(PackedSectionFormatError):
            self.codec.encode(invalid_child)

    def test_unknown_version_allows_only_unchanged_passthrough(self):
        data = MAGIC_BYTES + b"\x07" + b"name\x00\x00" + _node()
        document = self.codec.decode(data, allow_unknown_version=True)
        self.assertEqual(self.codec.encode(document), data)
        document.root.raw_data = b"changed"
        with self.assertRaises(PackedSectionFormatError):
            self.codec.encode(document)

    def test_analyze_reports_structure_without_mutating_document(self):
        document = self.codec.decode(packed_fixture())
        before = self.codec.encode(document)
        stats = self.codec.analyze(document)
        self.assertEqual(stats["node_count"], 5)
        self.assertEqual(stats["section_count"], 2)
        self.assertEqual(stats["value_count"], 3)
        self.assertEqual(stats["duplicate_sibling_names"], 1)
        self.assertEqual(self.codec.encode(document), before)

    def test_decode_uses_read_only_memoryviews_for_large_payloads(self):
        document = PackedSectionDocument(
            version=0, string_table=["large"],
            root=PackedNode(children=[PackedNode(
                name="large", name_index=0, node_kind="value",
                data_type=TYPE_STRING, raw_data=b"x" * 1024)]),
            trailing_data=b"tail" * 100)
        encoded = self.codec.encode(document)
        source = bytearray(encoded)
        parsed = self.codec.decode(source)
        large = parsed.root.children[0]
        self.assertIsInstance(large.raw_data, memoryview)
        self.assertTrue(large.raw_data.readonly)
        self.assertIsInstance(parsed.trailing_data, memoryview)
        source[-1] = ord("X")
        self.assertEqual(bytes(parsed.trailing_data), b"tail" * 100)
        self.assertEqual(self.codec.encode(parsed), encoded)

    def test_decode_keeps_small_payloads_as_bytes(self):
        document = self.codec.decode(packed_fixture())
        self.assertIsInstance(document.root.children[0].raw_data, bytes)

    def test_streaming_encoder_matches_bytes_encoder_for_rebuilds(self):
        document = self.codec.decode(packed_fixture())
        document.root.add_child(PackedNode(
            name="streamed", node_kind="value", data_type=TYPE_STRING,
            raw_data=b"large-payload" * 100))
        expected = self.codec.encode(document)
        output = io.BytesIO()
        written = self.codec.encode_to(document, output)
        self.assertEqual(written, len(expected))
        self.assertEqual(output.getvalue(), expected)

    def test_streaming_encoder_preserves_duplicate_string_table_indices(self):
        document = self.codec.decode(packed_fixture())
        self.assertEqual(
            [node.name_index for node in document.root.children[:2]], [0, 1])
        document.root.children[0].raw_data = b"edited"
        output = io.BytesIO()
        self.codec.encode_to(document, output)
        restored = self.codec.decode(output.getvalue())
        self.assertEqual(
            [node.name_index for node in restored.root.children[:2]], [0, 1])

    def test_streaming_encoder_supports_short_writes(self):
        document = self.codec.decode(packed_fixture())
        document.root.children[0].raw_data = b"changed"
        expected = self.codec.encode(document)

        class ShortWriter:
            def __init__(self):
                self.output = bytearray()

            def write(self, data):
                count = min(3, len(data))
                self.output.extend(data[:count])
                return count

        writer = ShortWriter()
        written = self.codec.encode_to(document, writer)
        self.assertEqual(written, len(expected))
        self.assertEqual(bytes(writer.output), expected)

    def test_streaming_encoder_preserves_original_unknown_version(self):
        data = MAGIC_BYTES + bytes((7,)) + b"name" + bytes((0, 0)) + _node()
        document = self.codec.decode(data, allow_unknown_version=True)
        output = io.BytesIO()
        self.assertEqual(self.codec.encode_to(document, output), len(data))
        self.assertEqual(output.getvalue(), data)

    def test_model_worker_uses_and_preserves_wot_profile(self):
        raw = base64.b64decode(WOT_CYLINDER_MODEL_B64)
        worker = ModelWorker()
        document = worker.decode(raw)
        self.assertEqual(
            document["packed_section_metadata"]["profile"], "wot_client")
        self.assertEqual(worker.encode(document), raw)

    def test_empty_float_payload_has_a_typed_worker_projection(self):
        from include.packed_section_worker_support import scalar_document_value
        value = scalar_document_value(TYPE_FLOAT, b"")
        self.assertEqual(value["type"], "float")
        self.assertEqual(value["value"], "")

    def test_memory_mapped_file_decode_materializes_and_closes(self):
        payload = b"large-resource-payload-" * 40
        root = _node(0, b"", [(0, TYPE_STRING, payload)])
        raw = MAGIC_BYTES + b"\x00" + b"large\x00\x00" + root
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "large.model")
            with open(path, "wb") as stream:
                stream.write(raw)

            document = self.codec.decode_file(
                path, profile=WOT_CLIENT_PROFILE)
            self.assertTrue(document.is_memory_mapped)
            self.assertIsInstance(document.original_bytes, memoryview)
            self.assertIsInstance(
                document.root.children[0].raw_data, memoryview)
            self.assertEqual(self.codec.encode(document), raw)

            self.assertTrue(document.close())
            self.assertFalse(document.is_memory_mapped)
            self.assertIsInstance(document.original_bytes, bytes)
            self.assertIsInstance(document.root.children[0].raw_data, bytes)
            self.assertEqual(self.codec.encode(document), raw)

    def test_mmap_materialization_does_not_hide_existing_edits(self):
        payload = b"original-" * 50
        root = _node(0, b"", [(0, TYPE_STRING, payload)])
        raw = MAGIC_BYTES + b"\x00" + b"large\x00\x00" + root
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "large.model")
            with open(path, "wb") as stream:
                stream.write(raw)
            document = self.codec.decode_file(
                path, profile=WOT_CLIENT_PROFILE)
            document.root.children[0].raw_data = b"edited"
            self.assertTrue(document.close())
            rebuilt = self.codec.encode(document)
            self.assertNotEqual(rebuilt, raw)
            parsed = self.codec.decode(rebuilt, profile=WOT_CLIENT_PROFILE)
            self.assertEqual(parsed.root.children[0].raw_data, b"edited")

    def test_memory_mapped_file_close_waits_for_external_views(self):
        payload = b"x" * 400
        root = _node(0, b"", [(0, TYPE_STRING, payload)])
        raw = MAGIC_BYTES + b"\x00" + b"large\x00\x00" + root
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "large.model")
            with open(path, "wb") as stream:
                stream.write(raw)
            document = self.codec.decode_file(
                path, profile=WOT_CLIENT_PROFILE)
            external_view = document.root.children[0].raw_data
            self.assertFalse(document.close())
            self.assertTrue(document.is_memory_mapped)
            external_view.release()
            self.assertTrue(document.close())
            self.assertFalse(document.is_memory_mapped)

    def test_non_mapped_file_decode_owns_bytes(self):
        raw = packed_fixture()
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "resource.bin")
            with open(path, "wb") as stream:
                stream.write(raw)
            document = self.codec.decode_file(
                path, use_mmap=False, profile=WOT_CLIENT_PROFILE)
            self.assertFalse(document.is_memory_mapped)
            self.assertIsInstance(document.original_bytes, bytes)
            self.assertEqual(self.codec.encode(document), raw)

    def test_real_model_fixtures_roundtrip_byte_exactly(self):
        worker = ModelWorker()
        for encoded in (WOT_CYLINDER_MODEL_B64, WOT_SPHERE_MODEL_B64):
            raw = base64.b64decode(encoded)
            document = worker.decode(raw)
            self.assertEqual(
                document["packed_section_metadata"]["profile"], "wot_client")
            self.assertEqual(worker.encode(document), raw)

    def test_real_visual_processed_fixtures_roundtrip_byte_exactly(self):
        worker = VisualProcessedWorker()
        for encoded in (
                WOT_CYLINDER_VISUAL_PROCESSED_B64,
                WOT_SPHERE_VISUAL_PROCESSED_B64):
            raw = base64.b64decode(encoded)
            document = worker.decode(raw)
            self.assertEqual(
                document["packed_section_metadata"]["profile"], "wot_client")
            self.assertEqual(worker.encode(document), raw)

    def test_committed_original_wot_resources_roundtrip_byte_exactly(self):
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        fixtures = (
            ("res/objects/misc/bbox/cylinder_10m.model",
             ModelWorker(), "model"),
            ("res/objects/misc/bbox/sphere1.model",
             ModelWorker(), "model"),
            ("res/objects/misc/bbox/cylinder_10m.visual_processed",
             VisualProcessedWorker(), "visual_processed"),
            ("res/objects/misc/bbox/sphere1.visual_processed",
             VisualProcessedWorker(), "visual_processed"),
        )
        import xml.etree.ElementTree as ET
        for relative_path, worker, expected_root in fixtures:
            path = os.path.join(root, *relative_path.split("/"))
            with self.subTest(resource=relative_path):
                self.assertTrue(os.path.isfile(path), relative_path)
                with open(path, "rb") as stream:
                    original = stream.read()
                document = worker.decode(original)
                self.assertEqual(
                    document["packed_section_metadata"]["profile"],
                    "wot_client")
                self.assertEqual(document["readable_format"], "xml")
                readable_root = ET.fromstring(document["readable_text"])
                self.assertEqual(readable_root.tag, expected_root)
                self.assertTrue(list(readable_root))
                self.assertEqual(worker.encode(document), original)

    def test_workspace_writes_readable_xml_and_lossless_metadata_sidecars(self):
        from include.resource_workspace import (
            decode_packed_resource, encode_packed_metadata_resource)
        original = base64.b64decode(WOT_CYLINDER_MODEL_B64)
        with tempfile.TemporaryDirectory() as directory:
            source = os.path.join(directory, "cylinder_10m.model")
            with open(source, "wb") as stream:
                stream.write(original)

            result = decode_packed_resource(source, directory, overwrite=True)
            self.assertTrue(result["readable_xml"])
            self.assertTrue(os.path.isfile(result["readable_path"]))
            self.assertTrue(os.path.isfile(result["metadata_path"]))
            with open(result["readable_path"], "rb") as stream:
                readable = stream.read()
            import xml.etree.ElementTree as ET
            self.assertEqual(ET.fromstring(readable).tag, "model")

            rebuilt_path = os.path.join(directory, "roundtrip.model")
            encode_packed_metadata_resource(
                result["metadata_path"], rebuilt_path, overwrite=True)
            with open(rebuilt_path, "rb") as stream:
                self.assertEqual(stream.read(), original)
            with open(source, "rb") as stream:
                self.assertEqual(stream.read(), original)

    def test_explicit_wot_profile_decodes_real_repository_model(self):
        raw = base64.b64decode(WOT_CYLINDER_MODEL_B64)
        document = self.codec.decode(raw, profile=WOT_CLIENT_PROFILE)
        self.assertEqual(document.profile_name, "wot_client")
        self.assertEqual(document.record_layout, "HI")
        self.assertEqual(
            [child.name for child in document.root.children],
            ["nodelessVisual", "visibilityBox"])
        self.assertEqual(self.codec.encode(document), raw)

    def test_u16_compat_profile_supports_unsigned_key_indices(self):
        table = b"tag\x00" * 32769 + b"\x00"
        descriptor = (TYPE_STRING << 28) | 1
        root = (
            struct.pack("<HI", 1, 0) +
            struct.pack("<HI", 32768, descriptor) + b"x")
        raw = MAGIC_BYTES + b"\x00" + table + root
        document = self.codec.decode(raw, profile=WOT_U16_COMPAT_PROFILE)
        child = document.root.children[0]
        self.assertEqual(child.name_index, 32768)
        self.assertEqual(child.name, "tag")
        self.assertEqual(self.codec.encode(document), raw)
        from include.packed_section_worker_support import decode_packed_section
        detected = decode_packed_section(raw)
        self.assertEqual(detected.profile_name, "wot_u16_compat")

    def test_bigworld_201_profile_uses_logical_hi_wire_layout(self):
        raw = packed_fixture(layout="HI")
        document = self.codec.decode(raw, profile=BIGWORLD_2_0_1_PROFILE)
        self.assertEqual(document.profile_name, "bigworld_2_0_1")
        self.assertEqual(document.record_layout, "HI")
        self.assertEqual(self.codec.encode(document), raw)

    def test_legacy_ih_layout_is_explicitly_separated_from_engine_profiles(self):
        raw = packed_fixture(layout="IH")
        document = self.codec.decode(raw, profile=LEGACY_IH_COMPAT_PROFILE)
        self.assertEqual(document.profile_name, "legacy_ih_compat")
        self.assertEqual(document.record_layout, "IH")
        self.assertEqual(self.codec.encode(document), raw)

    def test_profile_registry_rejects_invalid_and_unregistered_profiles(self):
        from include.PackedSection_codec import PackedSectionProfile, get_profile
        with self.assertRaises(ValueError):
            PackedSectionProfile("bad", "ZZ", True, True)
        custom = PackedSectionProfile("custom", "HI", True, True)
        with self.assertRaises(ValueError):
            get_profile(custom)
        self.assertIs(get_profile("wot_client"), WOT_CLIENT_PROFILE)

    def test_profile_survives_metadata_serialization(self):
        raw = base64.b64decode(WOT_CYLINDER_MODEL_B64)
        document = self.codec.decode(raw, profile=WOT_CLIENT_PROFILE)
        restored = PackedSectionDocument.from_dict(document.to_dict())
        self.assertEqual(restored.profile_name, "wot_client")
        self.assertEqual(self.codec.encode(restored), raw)

    def test_encrypted_blob_helpers_require_and_use_profile_keys(self):
        payload = b"\x00binary\xffpayload"
        encrypted_bw = encrypt_encrypted_blob(
            payload, profile=BIGWORLD_2_0_1_PROFILE)
        encrypted_shipped = encrypt_encrypted_blob(
            payload, profile=BIGWORLD_2_0_1_SHIPPED_PROFILE)
        encrypted_wot = encrypt_encrypted_blob(
            payload, profile=WOT_14_4_1_PROFILE)
        self.assertEqual(encrypted_bw[0], 1)
        self.assertEqual(encrypted_shipped[0], 1)
        self.assertEqual(encrypted_wot[0], 1)
        self.assertEqual(
            decrypt_encrypted_blob(
                encrypted_bw, profile=BIGWORLD_2_0_1_PROFILE), payload)
        self.assertEqual(
            decrypt_encrypted_blob(
                encrypted_shipped, profile=BIGWORLD_2_0_1_SHIPPED_PROFILE),
            payload)
        self.assertEqual(
            decrypt_encrypted_blob(
                encrypted_wot, profile=WOT_14_4_1_PROFILE), payload)
        self.assertEqual(decrypt_encrypted_blob(b"\x00" + payload, key=0x9C),
                         payload)
        with self.assertRaises(ValueError):
            decrypt_encrypted_blob(encrypted_bw)
        with self.assertRaises(PackedSectionFormatError):
            decrypt_encrypted_blob(b"\x02bad", key=0x9C)

    def test_integer_cast_and_matrix34_helpers(self):
        self.assertEqual(decode_integer_cast(b"\xff"), 0xFFFFFFFF)
        self.assertEqual(decode_integer_cast(b"\xff", signed=True), -1)
        rows = (
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
            (2.0, 3.0, 4.0),
        )
        raw = encode_matrix34(rows)
        self.assertEqual(len(raw), 48)
        self.assertEqual(decode_matrix34(raw), rows)

    def test_scalar_text_projection_matches_blob_and_bool_semantics(self):
        self.assertEqual(scalar_to_text(TYPE_BOOL, b"\x00"), "true")
        self.assertEqual(scalar_to_text(TYPE_BOOL, b""), "false")
        blob = b"\xad\xeb(\xba\xb7\x1e\xb3\xf9"
        encoded = base64.b64encode(blob).decode("ascii")
        self.assertEqual(scalar_to_text(TYPE_BLOB, blob), encoded)
        self.assertEqual(scalar_from_text(TYPE_BLOB, encoded), blob)
        hex_text = "0x" + blob.hex()
        self.assertEqual(
            scalar_to_text(TYPE_BLOB, blob, blob_format="hex"), hex_text)
        self.assertEqual(
            scalar_from_text(TYPE_BLOB, hex_text, blob_format="hex"), blob)
        self.assertEqual(
            scalar_to_text(TYPE_FLOAT, struct.pack("<12f", *range(12))), "")
        self.assertEqual(scalar_to_text(TYPE_FLOAT, b""), "")
        self.assertEqual(
            scalar_to_text(TYPE_FLOAT, struct.pack("<f", 1.25)), "1.250000")

    def test_packed_node_exposes_bigworld_typed_accessors(self):
        integer = PackedNode(
            node_kind="value", data_type=TYPE_INT, raw_data=b"\xff")
        self.assertEqual(integer.as_int(), -1)
        self.assertEqual(integer.as_uint(), 0xFFFFFFFF)
        wide_integer = PackedNode(
            node_kind="value", data_type=TYPE_INT,
            raw_data=struct.pack("<q", 1 << 40))
        self.assertEqual(
            wide_integer.as_float(), float(wide_integer.as_int()))

        boolean = PackedNode(
            node_kind="value", data_type=TYPE_BOOL, raw_data=b"\x00")
        self.assertTrue(boolean.as_bool())

        vector = PackedNode(
            node_kind="value", data_type=TYPE_FLOAT,
            raw_data=struct.pack("<3f", 1.0, 2.0, 3.0))
        self.assertEqual(vector.as_vector3(), (1.0, 2.0, 3.0))

        text = PackedNode(
            node_kind="value", data_type=TYPE_STRING, raw_data=b"4 5 6")
        self.assertEqual(text.as_vector3(), (4.0, 5.0, 6.0))
        self.assertEqual(text.as_float(), 4.0)

        blob = PackedNode(
            node_kind="value", data_type=TYPE_BLOB, raw_data=b"raw")
        self.assertEqual(blob.as_blob(), b"raw")
        self.assertEqual(blob.as_string(blob_format="hex"), "0x726177")

    def test_matrix34_row_section_can_be_collapsed_to_packed_value(self):
        section = PackedNode(name="transform", node_kind="section", data_type=0)
        rows = (
            "1 0 0",
            "0 1 0",
            "0 0 1",
            "5 10 15",
        )
        for index, row in enumerate(rows):
            section.add_child(PackedNode(
                name="row%d" % index, node_kind="value",
                data_type=TYPE_STRING, raw_data=row.encode("ascii")))
        self.assertTrue(section.is_matrix34_section)
        self.assertEqual(section.as_matrix34()[3], (5.0, 10.0, 15.0, 1.0))
        packed = section.to_matrix34_value()
        self.assertTrue(packed.is_matrix34)
        self.assertEqual(packed.matrix34_rows()[3], (5.0, 10.0, 15.0))
        self.assertEqual(packed.children, [])

    def test_conservative_bigworld_scalar_inference(self):
        self.assertEqual(
            infer_scalar_from_text("true"), (TYPE_BOOL, b"\x01"))
        self.assertEqual(
            infer_scalar_from_text("false"), (TYPE_BOOL, b""))
        self.assertEqual(
            infer_scalar_from_text("42"), (TYPE_INT, b"\x2a"))
        self.assertEqual(
            infer_scalar_from_text("0042"),
            (TYPE_BLOB, base64.b64decode("0042")))
        self.assertEqual(
            infer_scalar_from_text("9223372036854775808"),
            (TYPE_STRING, b"9223372036854775808"))
        self.assertEqual(
            infer_scalar_from_text("YWJj"), (TYPE_BLOB, b"abc"))
        self.assertEqual(
            infer_scalar_from_text("not base64"),
            (TYPE_STRING, b"not base64"))

        def formatter(values):
            return " ".join("%.6f" % value for value in values)
        type_id, raw = infer_scalar_from_text(
            "1.000000 2.000000", float_formatter=formatter)
        self.assertEqual(type_id, TYPE_FLOAT)
        self.assertEqual(struct.unpack("<2f", raw), (1.0, 2.0))
        self.assertEqual(
            infer_scalar_from_text("1.0", float_formatter=formatter),
            (TYPE_STRING, b"1.0"))

    def test_matrix34_accessor_supports_packed_value_and_row_sections(self):
        rows = (
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
            (5.0, 10.0, 15.0),
        )
        packed = PackedNode(
            node_kind="value", data_type=TYPE_FLOAT,
            raw_data=encode_matrix34(rows))
        matrix = packed.as_matrix34()
        self.assertEqual(matrix[3], (5.0, 10.0, 15.0, 1.0))

        section = PackedNode(node_kind="section", data_type=0)
        for index, row in enumerate(rows):
            section.add_child(PackedNode(
                name="row%d" % index, node_kind="value",
                data_type=TYPE_FLOAT, raw_data=struct.pack("<3f", *row)))
        self.assertEqual(section.as_matrix34(), matrix)

    def test_matrix34_node_exposes_virtual_rows_without_mutating_tree(self):
        rows = (
            (1.0, 0.0, 0.0),
            (0.0, 1.0, 0.0),
            (0.0, 0.0, 1.0),
            (2.0, 3.0, 4.0),
        )
        node = PackedNode(
            node_kind="value", data_type=TYPE_FLOAT,
            raw_data=encode_matrix34(rows))
        self.assertTrue(node.is_matrix34)
        self.assertEqual(node.matrix34_rows(), rows)
        self.assertEqual(node.children, [])
        self.assertEqual(node.count_children(), 4)
        self.assertEqual(node.open_child(3).name, "row3")
        self.assertEqual(node.open_child(3).as_vector3(), rows[3])
        self.assertEqual(node.find_child("row2").as_vector3(), rows[2])
        with self.assertRaises(ValueError):
            node.add_child(PackedNode(name="bad"))
        self.assertEqual(node.as_string(), "")


class ResourceWorkerTests(unittest.TestCase):
    def test_model_worker_adds_conservative_semantic_view(self):
        source = (
            b"<model><nodelessVisual>objects/misc/bbox/sphere1.visual</nodelessVisual>"
            b"<visibilityBox><min>-1 -1 -11</min>"
            b"<max>1 1 11</max></visibilityBox></model>")
        packed = XMLWorker().encode_packed_section(source)
        document = ModelWorker().decode(packed)
        semantic = document["semantic"]
        self.assertEqual(semantic["schema"], "bigworld_model")
        self.assertEqual(
            semantic["visual_reference"],
            "objects/misc/bbox/sphere1.visual")
        self.assertEqual(
            semantic["visibility_box"]["min"], [-1.0, -1.0, -11.0])
        self.assertEqual(
            semantic["visibility_box"]["max"], [1.0, 1.0, 11.0])
        self.assertEqual(ModelWorker().encode(document), packed)

    def test_visual_processed_worker_indexes_geometry_and_transform(self):
        source = (
            b"<visual_processed><boundingBox><min>-1 -2 -3</min>"
            b"<max>1 2 3</max></boundingBox><transform>"
            b"<row0>1 0 0</row0><row1>0 1 0</row1>"
            b"<row2>0 0 1</row2><row3>4 5 6</row3></transform>"
            b"<geometry><geometrySize>128</geometrySize>"
            b"<groupOrigin>1 2 3</groupOrigin></geometry>"
            b"</visual_processed>")
        packed = XMLWorker().encode_packed_section(source)
        worker = VisualProcessedWorker()
        document = worker.decode(packed)
        semantic = document["semantic"]
        self.assertEqual(
            semantic["schema"], "bigworld_visual_processed")
        self.assertEqual(
            semantic["bounding_box"]["min"], [-1.0, -2.0, -3.0])
        self.assertEqual(
            semantic["transform"][0]["matrix34"][3], [4.0, 5.0, 6.0])
        self.assertEqual(len(semantic["geometry"]), 1)
        self.assertIn("geometrySize", semantic["geometry"][0])
        self.assertEqual(worker.encode(document), packed)

    def test_model_and_visual_processed_use_shared_codec_and_roundtrip(self):
        data = packed_fixture()
        for worker in (ModelWorker(), VisualProcessedWorker()):
            document = worker.decode(data)
            self.assertEqual(document["format"], "BigWorldPackedSection")
            self.assertEqual(worker.encode(document), data)

    def test_visual_text_preserves_bom_crlf_and_encoding(self):
        data = b"\xef\xbb\xbf<visual>\r\n  <name>Tank</name>\r\n</visual>"
        worker = VisualWorker()
        document = worker.decode(data)
        self.assertTrue(document["xml_valid"])
        self.assertEqual(worker.encode(document), data)

    def test_model_worker_rebuilds_edits_using_the_shared_codec(self):
        data = packed_fixture()
        worker = ModelWorker()
        document = worker.decode(data)
        document["root"]["children"][0]["value"] = "changed"
        rebuilt = worker.encode(document)
        parsed = PackedSectionCodec().decode(rebuilt)
        self.assertEqual(parsed.root.children[0].raw_data, b"changed")

    def test_model_and_visual_processed_sidecars_edit_matrix34(self):
        packed = XMLWorker().encode_packed_section(
            b"<root><transform><row0>1 0 0</row0><row1>0 1 0</row1>"
            b"<row2>0 0 1</row2><row3>4 5 6</row3></transform></root>")
        for worker in (ModelWorker(), VisualProcessedWorker()):
            with self.subTest(extension=worker.extension):
                document = worker.decode(packed)
                matrix = document["root"]["children"][0]
                matrix["matrix34_rows"][0] = [2.0, 0.0, 0.0]
                rebuilt = worker.encode(document)
                node = PackedSectionCodec().decode(rebuilt).root.children[0]
                self.assertEqual(node.as_matrix34()[0][:3], (2.0, 0.0, 0.0))

    def test_model_detects_xml_by_content(self):
        data = b"<model>\n    <name>Tank</name>\n</model>"
        worker = ModelWorker()
        self.assertEqual(worker.detect(data), "xml")
        document = worker.decode(data)
        self.assertEqual(document["format"], "BigWorldModelXML")
        self.assertEqual(worker.encode(document), data)

    def test_xml_worker_formats_xml_without_changing_leaf_text(self):
        data = b"<root><items><item><name>Tank</name></item></items></root>"
        worker = XMLWorker()
        document = worker.decode(data)
        self.assertIn("\n    <items>", document["text"])
        self.assertIn("<name>Tank</name>", document["text"])
        self.assertEqual(worker.encode(document), data)

    def test_bigworld_vector_and_blob_scalar_inference(self):
        from include.resource_workspace import encode_packed_section_bytes
        source = (
            b"<root><vector>1.000000 2.000000 3.000000</vector>"
            b"<text>1 2 3</text><blob>SGVsbG8=</blob></root>")
        document = PackedSectionCodec().decode(
            encode_packed_section_bytes(source))
        vector, text_value, blob = document.root.children
        self.assertEqual((vector.data_type, len(vector.raw_data)), (3, 12))
        self.assertEqual((text_value.data_type, text_value.raw_data), (1, b"1 2 3"))
        self.assertEqual((blob.data_type, blob.raw_data), (5, b"Hello"))

    def test_matrix34_uses_bigworld_float_blob_and_restores_rows(self):
        from include.resource_workspace import (
            encode_packed_section_bytes, decode_packed_section_bytes)
        source = (
            b"<root><transform>"
            b"<row0>1 0 0</row0><row1>0 1 0</row1>"
            b"<row2>0 0 1</row2><row3>4 5 6</row3>"
            b"</transform></root>")
        packed = encode_packed_section_bytes(source)
        document = PackedSectionCodec().decode(packed)
        matrix = document.root.find_children("transform")[0]
        self.assertEqual(matrix.node_kind, "value")
        self.assertEqual(matrix.data_type, 3)
        self.assertEqual(len(matrix.raw_data), 48)
        restored = __import__("xml.etree.ElementTree", fromlist=["ElementTree"])
        root = restored.fromstring(decode_packed_section_bytes(packed))
        self.assertEqual(
            root.find("transform/row3").text, "4.000000 5.000000 6.000000")

    def test_bigworld_bool_false_uses_empty_payload(self):
        from include.resource_workspace import encode_packed_section_bytes
        packed = encode_packed_section_bytes(
            b"<root><enabled>false</enabled></root>")
        document = PackedSectionCodec().decode(packed)
        enabled = document.root.find_children("enabled")[0]
        self.assertEqual(enabled.data_type, 4)
        self.assertEqual(enabled.raw_data, b"")

    def test_xml_worker_typed_sidecar_edits_preserve_duplicate_tags(self):
        worker = XMLWorker()
        original = worker.decode(packed_fixture())
        typed = original["typed_document"]
        children = typed["root"]["children"]
        duplicates = [item for item in children if item["name"] == "duplicate"]
        self.assertGreaterEqual(len(duplicates), 2)
        second_original = dict(duplicates[1])

        duplicates[0]["value"] = "edited-first"
        typed["root"]["children"].append({
            "name": "added_by_typed_editor",
            "name_index": None,
            "node_kind": "value",
            "type": "string",
            "type_id": 1,
            "value": "new value",
            "value_display": "new value",
            "original_value": None,
            "raw_base64": "",
        })
        rebuilt = worker.encode(original)
        decoded = worker.decode(rebuilt)
        rebuilt_children = decoded["typed_document"]["root"]["children"]
        rebuilt_duplicates = [
            item for item in rebuilt_children if item["name"] == "duplicate"]
        self.assertEqual(len(rebuilt_duplicates), len(duplicates))
        self.assertEqual(rebuilt_duplicates[0]["value"], "edited-first")
        self.assertEqual(
            rebuilt_duplicates[1]["raw_base64"], second_original["raw_base64"])
        added = [
            item for item in rebuilt_children
            if item["name"] == "added_by_typed_editor"]
        self.assertEqual(len(added), 1)
        self.assertEqual(added[0]["value"], "new value")

    def test_xml_worker_typed_sidecar_can_rename_without_rewriting_shared_name(self):
        worker = XMLWorker()
        document = worker.decode(packed_fixture())
        children = document["typed_document"]["root"]["children"]
        duplicates = [item for item in children if item["name"] == "duplicate"]
        original_index = duplicates[0]["name_index"]
        expected_new_index = len(
            document["typed_document"]["packed_section_metadata"]["string_table"])
        duplicates[0]["name"] = "renamed_duplicate"

        rebuilt = worker.encode(document)
        decoded = worker.decode(rebuilt)
        rebuilt_children = decoded["typed_document"]["root"]["children"]
        self.assertEqual(rebuilt_children[0]["name"], "renamed_duplicate")
        self.assertEqual(rebuilt_children[0]["name_index"], expected_new_index)
        self.assertEqual(rebuilt_children[1]["name"], "duplicate")
        self.assertEqual(rebuilt_children[1]["name_index"], original_index + 1)

    def test_xml_worker_typed_sidecar_edits_matrix34_rows(self):
        worker = XMLWorker()
        source = (
            b"<root><transform><row0>1 0 0</row0><row1>0 1 0</row1>"
            b"<row2>0 0 1</row2><row3>4 5 6</row3></transform></root>")
        packed = worker.encode_packed_section(source)
        document = worker.decode(packed)
        matrix = document["typed_document"]["root"]["children"][0]
        self.assertEqual(len(matrix["matrix34_rows"]), 4)
        matrix["matrix34_rows"][3] = [7.0, 8.0, 9.0]

        rebuilt = worker.encode(document)
        decoded = worker.decode(rebuilt)
        rows = decoded["typed_document"]["root"]["children"][0]["matrix34_rows"]
        self.assertEqual(rows[3], [7.0, 8.0, 9.0])

    def test_xml_worker_preserves_xmlref_namespace_prefix(self):
        worker = XMLWorker()
        source = (
            b'<root xmlns:xmlref="http://bwt/xmlref">'
            b'<item /></root>')
        packed = worker.encode_packed_section(source)
        decoded = worker.decode(packed)
        self.assertIn(
            'xmlns:xmlref="http://bwt/xmlref"', decoded["text"])
        rebuilt = worker.encode_packed_section(decoded["text"])
        decoded_again = worker.decode(rebuilt)
        self.assertIn(
            'xmlns:xmlref="http://bwt/xmlref"', decoded_again["text"])

    def test_xml_worker_decodes_packed_section(self):
        worker = XMLWorker()
        document = worker.decode(packed_fixture())
        self.assertEqual(document["kind"], "packed_section")
        self.assertEqual(document["packed_metadata"]["profile"], "wot_client")
        self.assertIn("<duplicate>first</duplicate>", document["text"])
        self.assertIn("base64:/wB1bmtub3du", document["text"])

    def test_xml_worker_falls_back_to_explicit_legacy_ih_profile(self):
        document = XMLWorker().decode(packed_fixture(layout="IH"))
        self.assertEqual(
            document["packed_metadata"]["profile"], "legacy_ih_compat")

    def test_edited_xml_workers_restore_real_utf8_bom_bytes(self):
        source = b"\xef\xbb\xbf<model><name>Tank</name></model>"
        model = ModelWorker()
        document = model.decode(source)
        document["text"] = document["text"].replace("Tank", "Edited")
        rebuilt = model.encode(document)
        self.assertTrue(rebuilt.startswith(b"\xef\xbb\xbf"))
        self.assertIn(b"<name>Edited</name>", rebuilt)

        source = b"\xef\xbb\xbf<visual_processed><name>Tank</name></visual_processed>"
        worker = VisualProcessedWorker()
        document = worker.decode(source)
        document["text"] = document["text"].replace("Tank", "Edited")
        rebuilt = worker.encode(document)
        self.assertTrue(rebuilt.startswith(b"\xef\xbb\xbf"))
        self.assertIn(b"<name>Edited</name>", rebuilt)

    def test_packed_xml_worker_refuses_to_silently_discard_text_edits(self):
        worker = XMLWorker()
        document = worker.decode(packed_fixture())
        self.assertEqual(worker.encode(document), packed_fixture())
        document["text"] = document["text"].replace("first", "changed")
        with self.assertRaisesRegex(ValueError, "cannot be rebuilt losslessly"):
            worker.encode(document)

    def test_worker_bool_projection_uses_nonempty_payload_semantics(self):
        from include.packed_section_worker_support import scalar_document_value
        self.assertEqual(scalar_document_value(TYPE_BOOL, b"\x00")["value"], "true")
        self.assertEqual(
            scalar_document_value(TYPE_BOOL, b"\x00\x00")["value"], "true")
        self.assertEqual(scalar_document_value(TYPE_BOOL, b"")["value"], "false")

    def test_worker_scalar_bool_and_zero_integer_use_canonical_payloads(self):
        from include.packed_section_worker_support import _typed_scalar_bytes
        true_value = {
            "type": "bool", "type_id": 4, "value": "true",
            "original_value": "false", "raw_base64": "",
        }
        false_value = dict(true_value, value="false")
        self.assertEqual(_typed_scalar_bytes(true_value), (4, b"\x01"))
        self.assertEqual(_typed_scalar_bytes(false_value), (4, b""))

        zero_value = {
            "type": "int", "type_id": 2, "value": "0",
            "original_value": "1", "raw_base64": "AQ==",
        }
        self.assertEqual(_typed_scalar_bytes(zero_value), (2, b""))

    def test_nonstandard_float_payload_length_is_not_rendered_as_float(self):
        from include.xml_worker import _scalar_text
        raw = b"x" * 20
        self.assertEqual(
            _scalar_text(3, raw),
            "base64:" + base64.b64encode(raw).decode("ascii"))

    def test_codec_scalar_helpers_use_bigworld_safe_representations(self):
        self.assertEqual(decode_scalar(TYPE_INT, b""), 0)
        self.assertEqual(encode_scalar(TYPE_INT, 0), b"")
        self.assertEqual(encode_scalar(TYPE_INT, 127), b"\x7f")
        self.assertEqual(encode_scalar(TYPE_INT, 128), b"\x80\x00")
        self.assertTrue(decode_scalar(TYPE_BOOL, b"\x00"))
        self.assertEqual(encode_scalar(TYPE_BOOL, True), b"\x01")
        self.assertEqual(encode_scalar(TYPE_BOOL, False), b"")
        self.assertEqual(
            decode_scalar(TYPE_FLOAT, struct.pack("<3f", 1, 2, 3)),
            (1.0, 2.0, 3.0))
        with self.assertRaises(PackedSectionFormatError):
            decode_scalar(TYPE_FLOAT, b"x" * 20)

    def test_codec_keeps_encrypted_blob_payloads_opaque(self):
        payload = b"\x00\xffencrypted"
        self.assertEqual(decode_scalar(TYPE_ENCRYPTED_BLOB, payload), payload)
        self.assertEqual(encode_scalar(TYPE_ENCRYPTED_BLOB, payload), payload)

    def test_xml_worker_detects_and_rebuilds_bom_xml(self):
        source = b"\xef\xbb\xbf<root><name>Tank</name></root>"
        worker = XMLWorker()
        document = worker.decode(source)
        self.assertEqual(document["kind"], "xml")
        self.assertTrue(document["had_utf8_bom"])
        document["text"] = document["text"].replace("Tank", "Edited")
        rebuilt = worker.encode(document)
        self.assertTrue(rebuilt.startswith(b"\xef\xbb\xbf"))
        self.assertIn(b"<name>Edited</name>", rebuilt)

    def test_streaming_preflight_rejects_bad_trailing_bytes(self):
        codec = PackedSectionCodec()
        document = codec.decode(packed_fixture())
        document.trailing_data = "not bytes"

        class Writer:
            def __init__(self):
                self.output = bytearray()

            def write(self, data):
                self.output.extend(data)
                return len(data)

        writer = Writer()
        with self.assertRaises(PackedSectionFormatError):
            codec.encode_to(document, writer)
        self.assertEqual(writer.output, b"")


if __name__ == "__main__":
    unittest.main()
