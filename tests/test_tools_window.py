"""Regression tests for the shared Tools batch worker."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from include import tools_window


class ToolsBatchTests(unittest.TestCase):
    def test_extension_allowlist_normalizes_values(self):
        self.assertEqual(
            tools_window.normalize_packed_extensions(["XML", ".Model"]),
            (".model", ".xml"))
        self.assertEqual(
            tools_window.normalize_packed_extensions(".visual"),
            (".visual",))
        self.assertEqual(tools_window.normalize_packed_extensions([]), ())

    def test_default_extensions_include_def(self):
        self.assertIn(".def", tools_window.DEFAULT_PACKED_EXTENSIONS)
        self.assertIn(
            ".def", tools_window.normalize_packed_extensions())

    def test_folder_collection_is_recursive_and_stably_sorted(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "z.xml").write_text("z", encoding="utf-8")
            nested = root / "nested"
            nested.mkdir()
            (nested / "a.model").write_text("a", encoding="utf-8")
            (nested / "skip.txt").write_text("skip", encoding="utf-8")

            files = tools_window.collect_resource_files(root, recursive=True)

            self.assertEqual(
                [path.relative_to(root).as_posix() for path in files],
                ["nested/a.model", "nested/skip.txt", "z.xml"])

    def test_decode_batch_only_calls_worker_for_configured_extensions(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            xml_path = root / "valid.xml"
            text_path = root / "ignore.txt"
            xml_path.write_bytes(b"packed")
            text_path.write_text("plain", encoding="utf-8")

            with patch.object(
                tools_window, "decode_packed_resource",
                return_value={"decoded": True, "path": str(xml_path)}
            ) as decoder:
                messages = []
                summary = tools_window.process_resource_batch(
                    [text_path, xml_path], root, "decode", (".xml",),
                    on_item=lambda index, total, message:
                    messages.append((index, total, message)))

            decoder.assert_called_once_with(xml_path, root, overwrite=True)
            self.assertEqual(summary, {
                "succeeded": 1, "skipped": 1, "errors": 0, "total": 2})
            self.assertIn("extension not in settings", messages[0][2])
            self.assertIn("decoded ->", messages[1][2])

    def test_batch_continues_after_a_file_error(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            first = root / "first.xml"
            second = root / "second.xml"
            first.write_bytes(b"bad")
            second.write_bytes(b"good")

            with patch.object(
                tools_window, "decode_packed_resource",
                side_effect=[
                    RuntimeError("broken resource"),
                    {"decoded": True, "path": str(second)},
                ],
            ):
                summary = tools_window.process_resource_batch(
                    [first, second], root, "decode", (".xml",))

            self.assertEqual(summary, {
                "succeeded": 1, "skipped": 0, "errors": 1, "total": 2})

    def test_decompile_batch_skips_non_pyc_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bytecode = root / "module.pyc"
            other = root / "module.py"
            bytecode.write_bytes(b"bytecode")
            other.write_text("source", encoding="utf-8")

            with patch.object(
                tools_window, "decompile_pyc_resource",
                return_value={"decompiled": True, "path": str(root / "module.py")}
            ) as decompiler:
                summary = tools_window.process_resource_batch(
                    [other, bytecode], root, "decompile", ())

            decompiler.assert_called_once_with(bytecode, root, overwrite=True)
            self.assertEqual(summary, {
                "succeeded": 1, "skipped": 1, "errors": 0, "total": 2})


if __name__ == "__main__":
    unittest.main()
