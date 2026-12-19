import json
import tempfile
import unittest
from pathlib import Path

import ai_assistant.knowledge_view as knowledge_view\nfrom ai_assistant.knowledge_view import export_readable_knowledge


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
                data = json.loads((Path(temp) / "knowledge" / (level + ".json")).read_text())
                self.assertEqual(data["topics"], [])


if __name__ == "__main__":
    unittest.main()
