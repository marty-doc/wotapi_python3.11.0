import json
import tempfile
import unittest
from pathlib import Path

import ai_assistant.knowledge_view as knowledge_view
from ai_assistant.knowledge_view import export_readable_knowledge


class ReadableKnowledgeTests(unittest.TestCase):
    def test_exports_five_level_documents_and_preserves_manual_fields(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            folder = root / "knowledge"
            folder.mkdir()
            path = folder / "lvl2_native_engine.json"
            path.write_text(json.dumps({
                "schema_version": "1.0",
                "meta": {"title": "Моё название"},
                "topics": [{
                    "id": "bigworld_camera", "title": "Моя статья",
                    "description": "Ручное описание", "summary": "Кратко",
                    "tags": ["manual"], "questions": ["Как работает камера?"],
                    "notes": ["Проверить позже"], "code_examples": [],
                    "related_ids": ["camera_matrix"], "facts": []
                }, {
                    "id": "manual_only", "title": "Ручная заметка",
                    "description": "Не удалять", "facts": []
                }]
            }), encoding="utf-8")
            facts = [{
                "level": "lvl2_native_engine", "subject": "BigWorld.Camera",
                "predicate": "has_member", "object": "position",
                "confidence": "verified", "rationale": "Наблюдалось в REPL",
                "evidence_ids": ["evidence-1"]
            }]
            result = export_readable_knowledge(root, facts, evidence_levels={"evidence-1": "lvl2_native_engine"})
            self.assertEqual(result["files"], 5)
            data = json.loads(path.read_text(encoding="utf-8"))
            topic = next(x for x in data["topics"] if x["id"] == "bigworld_camera")
            self.assertEqual(topic["description"], "Ручное описание")
            self.assertEqual(topic["tags"], ["manual"])
            self.assertEqual(topic["facts"][0]["evidence_ids"], ["evidence-1"])
            manual = next(x for x in data["topics"] if x["id"] == "manual_only")
            self.assertEqual(manual["description"], "Не удалять")
            self.assertTrue((folder / "README.md").exists())
            self.assertEqual(len(list(folder.glob("*.json"))), 5)

    def test_empty_export_still_creates_five_stable_documents(self):
        with tempfile.TemporaryDirectory() as temp:
            result = export_readable_knowledge(temp, [], evidence_levels={})
            self.assertEqual(result["files"], 5)
            for level in ("lvl1_executable", "lvl2_native_engine", "lvl3_python_runtime",
                          "lvl4_python_client", "lvl5_data_resources"):
                data = json.loads((Path(temp) / "knowledge" / (level + ".json")).read_text(encoding="utf-8"))
                self.assertEqual(data["topics"], [])


    def test_repl_module_observations_create_topics_without_ai_facts(self):
        with tempfile.TemporaryDirectory() as temp:
            observations = [{
                "id": "repl-module-1",
                "level": "lvl4_python_client",
                "source": "module-inspection:gui.example",
                "response": repr({
                    "module": "gui.example", "status": "ok", "count": 3,
                    "symbols": ["Controller", "create_view", "EVENT_NAME"],
                    "details": [{"name": "Controller"}],
                }),
            }, {
                "id": "repl-native-1",
                "level": "lvl2_native_engine",
                "source": "native-module:BigWorld",
                "response": json.dumps({
                    "module": "BigWorld",
                    "symbols": [{"name": "player"}, {"name": "callback"}],
                }),
            }]
            result = export_readable_knowledge(
                temp, [], evidence_levels={}, observations=observations
            )
            self.assertEqual(result["topics"], 2)
            client = json.loads((Path(temp) / "knowledge" /
                                 "lvl4_python_client.json").read_text(encoding="utf-8"))
            topic = next(item for item in client["topics"]
                         if item["title"] == "gui.example")
            runtime = topic["runtime_observations"][0]
            self.assertEqual(runtime["status"], "ok")
            self.assertEqual(runtime["symbol_count"], 3)
            self.assertEqual(runtime["symbols_preview"],
                             ["Controller", "create_view", "EVENT_NAME"])
            self.assertEqual(runtime["evidence_ids"], ["repl-module-1"])
            native = json.loads((Path(temp) / "knowledge" /
                                 "lvl2_native_engine.json").read_text(encoding="utf-8"))
            native_topic = next(item for item in native["topics"]
                                if item["title"] == "BigWorld")
            self.assertEqual(native_topic["runtime_observations"][0]["kind"],
                             "native_api_surface")

    def test_repeated_module_observations_merge_symbols_and_provenance(self):
        with tempfile.TemporaryDirectory() as temp:
            observations = []
            for index, symbols in enumerate((["Player", "Avatar"], ["Vehicle", "Avatar"])):
                observations.append({
                    "id": "repeat-%d" % index,
                    "level": "lvl4_python_client",
                    "source": "module-inspection:gui.shared",
                    "response": repr({
                        "module": "gui.shared", "status": "ok",
                        "count": len(symbols), "symbols": symbols,
                    }),
                })
            export_readable_knowledge(
                temp, [], evidence_levels={}, observations=observations
            )
            data = json.loads((Path(temp) / "knowledge" /
                               "lvl4_python_client.json").read_text(encoding="utf-8"))
            topic = next(item for item in data["topics"]
                         if item["title"] == "gui.shared")
            runtime = topic["runtime_observations"][0]
            self.assertEqual(runtime["symbols_preview"], ["Player", "Avatar", "Vehicle"])
            self.assertEqual(runtime["symbol_count"], 3)
            self.assertEqual(runtime["evidence_ids"], ["repeat-0", "repeat-1"])

    def test_many_repeated_observations_keep_bounded_symbols_and_all_provenance(self):
        with tempfile.TemporaryDirectory() as temp:
            observations = []
            for index in range(1200):
                observations.append({
                    "id": "bulk-%d" % index,
                    "level": "lvl4_python_client",
                    "source": "module-inspection:gui.bulk",
                    "response": repr({
                        "module": "gui.bulk", "status": "ok", "count": 1,
                        "symbols": ["Symbol%d" % index],
                    }),
                })
            result = export_readable_knowledge(
                temp, [], evidence_levels={}, observations=observations
            )
            self.assertEqual(result["topics"], 1)
            data = json.loads((Path(temp) / "knowledge" /
                               "lvl4_python_client.json").read_text(encoding="utf-8"))
            topic = next(item for item in data["topics"]
                         if item["title"] == "gui.bulk")
            runtime = topic["runtime_observations"][0]
            self.assertEqual(len(runtime["symbols_preview"]), 100)
            self.assertTrue(runtime["symbols_preview_truncated"])
            self.assertEqual(len(runtime["evidence_ids"]), 1200)
            self.assertEqual(runtime["evidence_ids"][0], "bulk-0")
            self.assertEqual(runtime["evidence_ids"][-1], "bulk-1199")

    def test_facts_without_provenance_are_not_assigned_to_a_guessed_level(self):
        with tempfile.TemporaryDirectory() as temp:
            export_readable_knowledge(temp, [{
                "subject": "BigWorld.Camera", "predicate": "has", "object": "position",
                "evidence_ids": ["missing"]
            }], evidence_levels={})
            path = Path(temp) / "knowledge" / "lvl2_native_engine.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(data["topics"], [])

    def test_oversized_document_does_not_replace_existing_json(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp) / "knowledge"
            folder.mkdir()
            path = folder / "lvl2_native_engine.json"
            original = '{"schema_version":"1.0","topics":[]}'
            path.write_text(original, encoding="utf-8")
            old_limit = knowledge_view.FILE_LIMIT_BYTES
            try:
                knowledge_view.FILE_LIMIT_BYTES = 10
                with self.assertRaisesRegex(RuntimeError, "exceeds readable JSON limit"):
                    export_readable_knowledge(temp, [], evidence_levels={})
                self.assertEqual(path.read_text(encoding="utf-8"), original)
            finally:
                knowledge_view.FILE_LIMIT_BYTES = old_limit


    def test_distinct_module_names_with_same_slug_remain_separate_topics(self):
        with tempfile.TemporaryDirectory() as temp:
            observations = []
            for index, name in enumerate(("a.b", "a_b")):
                observations.append({
                    "id": "collision-%d" % index,
                    "level": "lvl4_python_client",
                    "source": "module-inspection:" + name,
                    "response": repr({
                        "module": name, "status": "ok", "count": 1,
                        "symbols": ["symbol_%d" % index],
                    }),
                })
            result = export_readable_knowledge(
                temp, [], evidence_levels={}, observations=observations
            )
            self.assertEqual(result["topics"], 2)
            data = json.loads((Path(temp) / "knowledge" /
                               "lvl4_python_client.json").read_text(encoding="utf-8"))
            topics = {item["title"]: item for item in data["topics"]}
            self.assertEqual(set(topics), {"a.b", "a_b"})
            self.assertNotEqual(topics["a.b"]["id"], topics["a_b"]["id"])
            self.assertEqual(topics["a.b"]["runtime_observations"][0]["symbols_preview"],
                             ["symbol_0"])
            self.assertEqual(topics["a_b"]["runtime_observations"][0]["symbols_preview"],
                             ["symbol_1"])
            with tempfile.TemporaryDirectory() as reversed_temp:
                export_readable_knowledge(
                    reversed_temp, [], evidence_levels={},
                    observations=list(reversed(observations))
                )
                reversed_data = json.loads(
                    (Path(reversed_temp) / "knowledge" /
                     "lvl4_python_client.json").read_text(encoding="utf-8")
                )
                reversed_topics = {item["title"]: item["id"]
                                   for item in reversed_data["topics"]}
                self.assertEqual(
                    {name: item["id"] for name, item in topics.items()},
                    reversed_topics,
                )


    def test_vfs_directory_observation_is_exported_with_paths_and_provenance(self):
        with tempfile.TemporaryDirectory() as temp:
            observations = [{
                "id": "vfs-evidence-1",
                "level": "lvl5_data_resources",
                "source": "vfs-directory:scripts",
                "response": json.dumps({
                    "directory": "scripts",
                    "entries": [
                        {"path": "scripts/client", "name": "client",
                         "kind": "directory", "extension": ""},
                        {"path": "scripts/entities.xml", "name": "entities.xml",
                         "kind": "file", "extension": ".xml"},
                    ],
                    "error": "",
                    "truncated": False,
                }),
            }]
            result = export_readable_knowledge(
                temp, [], evidence_levels={}, observations=observations
            )
            self.assertEqual(result["topics"], 1)
            data = json.loads((Path(temp) / "knowledge" /
                               "lvl5_data_resources.json").read_text(encoding="utf-8"))
            topic = data["topics"][0]
            self.assertEqual(topic["title"], "VFS: scripts")
            runtime = topic["runtime_observations"][0]
            self.assertEqual(runtime["kind"], "vfs_directory_inventory")
            self.assertEqual(runtime["directory_count"], 1)
            self.assertEqual(runtime["file_count"], 1)
            self.assertEqual(runtime["entries_preview"][1]["path"],
                             "scripts/entities.xml")
            self.assertEqual(runtime["evidence_ids"], ["vfs-evidence-1"])


    def test_exact_fact_targets_create_evidence_linked_relations(self):
        with tempfile.TemporaryDirectory() as temp:
            facts = [
                {"subject": "BigWorld", "predicate": "uses", "object": "ResMgr",
                 "confidence": "supported", "evidence_ids": ["ev-1"]},
                {"subject": "ResMgr", "predicate": "exposes", "object": "DataSection",
                 "confidence": "verified", "evidence_ids": ["ev-2"]},
            ]
            result = export_readable_knowledge(
                temp, facts,
                evidence_levels={"ev-1": "lvl2_native_engine",
                                 "ev-2": "lvl2_native_engine"},
            )
            self.assertEqual(result["topics"], 2)
            data = json.loads((Path(temp) / "knowledge" /
                               "lvl2_native_engine.json").read_text(encoding="utf-8"))
            topics = {item["title"]: item for item in data["topics"]}
            relation = topics["BigWorld"]["relations"][0]
            self.assertEqual(relation["type"], "uses")
            self.assertEqual(relation["target_id"], topics["ResMgr"]["id"])
            self.assertEqual(relation["confidence"], "supported")
            self.assertEqual(relation["evidence_ids"], ["ev-1"])



if __name__ == "__main__":
    unittest.main()
