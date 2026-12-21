import ast
import codeop
import json
import unittest

from ai_assistant.vfs_inventory import (
    build_directory_probe, inventory_vfs, parse_directory_response,
)


class FakeRepl:
    def __init__(self, rows):
        self.rows = rows
        self.calls = []

    def request(self, source):
        self.calls.append(source)
        if not source.startswith("exec("):
            raise AssertionError("VFS probe must be one REPL statement")
        body = ast.literal_eval(source[len("exec("):-1])
        marker = "_p = "
        start = body.index(marker) + len(marker)
        end = body.index("\n", start)
        path = json.loads(body[start:end])
        return json.dumps(self.rows.get(path, {
            "directory": path, "entries": [], "error": ""
        }))


class FakeStore:
    def __init__(self):
        self.rows = []

    def add(self, *args):
        self.rows.append(args)


class VFSInventoryTests(unittest.TestCase):
    def test_probe_is_fixed_read_only_path_listing(self):
        source = build_directory_probe("scripts/client")
        self.assertIn("readDirectory", source)
        self.assertIn("isDir", source)
        self.assertIn("isFile", source)
        self.assertNotIn("openSection(_full)", source)
        self.assertNotIn("open(_full", source)
        self.assertIsNotNone(codeop.compile_command(source, "<vfs-test>", "single"))

    def test_rejects_parent_traversal_and_excluded_roots(self):
        with self.assertRaises(ValueError):
            build_directory_probe("../scripts")
        with self.assertRaises(ValueError):
            build_directory_probe("res_mods/gui")

    def test_response_filters_unsafe_paths(self):
        parsed = parse_directory_response(json.dumps({
            "directory": "",
            "entries": [
                {"path": "scripts/client", "name": "client", "kind": "directory"},
                {"path": "../outside", "name": "outside", "kind": "directory"},
                {"path": "mods/file.py", "name": "file.py", "kind": "file"},
            ],
            "error": "",
        }))
        self.assertEqual([x["path"] for x in parsed["entries"]], ["scripts/client"])

    def test_inventory_is_breadth_first_and_persists_directory_evidence(self):
        rows = {
            "": {"directory": "", "entries": [
                {"path": "scripts", "name": "scripts", "kind": "directory"},
                {"path": "gui", "name": "gui", "kind": "directory"}], "error": ""},
            "scripts": {"directory": "scripts", "entries": [
                {"path": "scripts/client", "name": "client", "kind": "directory"},
                {"path": "scripts/entities.xml", "name": "entities.xml", "kind": "file"}], "error": ""},
            "gui": {"directory": "gui", "entries": [], "error": ""},
            "scripts/client": {"directory": "scripts/client", "entries": [], "error": ""},
        }
        repl, store = FakeRepl(rows), FakeStore()
        summary = inventory_vfs(
            repl, store, lambda level, source, payload: source,
            log=lambda _message: None,
        )
        self.assertEqual([json.loads(call.split("_p = ", 1)[1].split("\n", 1)[0])
                          for call in repl.calls],
                         ["", "scripts", "gui", "scripts/client"])
        self.assertEqual(summary["directories"], 4)
        self.assertEqual(summary["files"], 1)
        self.assertTrue(summary["complete"])
        self.assertEqual(len(store.rows), 4)


    def test_invalid_repl_response_is_recorded_and_scan_continues(self):
        class EmptyFirstRepl(FakeRepl):
            def request(self, source):
                self.calls.append(source)
                if len(self.calls) == 1:
                    return "OK"
                return super().request(source)

        rows = {
            "scripts": {"directory": "scripts", "entries": [
                {"path": "scripts/a.py", "name": "a.py", "kind": "file"}
            ], "error": ""}
        }
        repl, store = EmptyFirstRepl(rows), FakeStore()
        summary = inventory_vfs(
            repl, store, lambda level, source, payload: source,
            log=lambda _message: None,
        )
        self.assertEqual(summary["directories"], 1)
        self.assertEqual(summary["errors"], 1)
        self.assertFalse(summary["complete"])
        self.assertEqual(len(store.rows), 1)
        saved = json.loads(store.rows[0][3])
        self.assertIn("Invalid/empty REPL VFS response", saved["error"])

    def test_global_entry_limit_includes_directories_and_stops_at_exact_cap(self):
        rows = {"": {"directory": "", "entries": [
            {"path": "d%02d" % index, "name": "d%02d" % index,
             "kind": "directory"} for index in range(50)], "error": ""}}
        for directory_index in range(50):
            directory = "d%02d" % directory_index
            rows[directory] = {"directory": directory, "entries": [
                {"path": "%s/f%03d.py" % (directory, index),
                 "name": "f%03d.py" % index, "kind": "file"}
                for index in range(500)], "error": ""}
        repl, store = FakeRepl(rows), FakeStore()
        summary = inventory_vfs(
            repl, store, lambda level, source, payload: source,
            log=lambda _message: None,
        )
        self.assertEqual(summary["entries_seen"], 20000)
        self.assertTrue(summary["entry_limit_reached"])
        self.assertFalse(summary["complete"])
        self.assertLessEqual(summary["entries_seen"], 20000)


if __name__ == "__main__":
    unittest.main()
