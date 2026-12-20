import json
import tempfile
import unittest
from pathlib import Path

from ai_assistant.knowledge_browser import LEVELS, _topic_text, load_knowledge


class KnowledgeBrowserTests(unittest.TestCase):
    def test_loads_existing_level_documents_and_reports_missing(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            level = LEVELS[0][0]
            (root / (level + ".json")).write_text(json.dumps({
                "schema_version": "1.0",
                "meta": {"title": "Executable"},
                "topics": [{"id": "world-of-tanks", "title": "WorldOfTanks.exe",
                            "facts": [{"predicate": "version", "value": "test"}]}]
            }), encoding="utf-8")
            documents, warnings = load_knowledge(root)
            self.assertEqual(len(documents), 1)
            self.assertEqual(documents[0]["topics"][0]["title"], "WorldOfTanks.exe")
            self.assertEqual(len(warnings), len(LEVELS) - 1)

    def test_corrupt_document_is_reported_not_fatal(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            level = LEVELS[0][0]
            (root / (level + ".json")).write_text("{broken", encoding="utf-8")
            documents, warnings = load_knowledge(root)
            self.assertEqual(documents, [])
            self.assertEqual(len(warnings), len(LEVELS))

    def test_search_text_includes_facts_and_runtime_symbols(self):
        topic = {
            "title": "BigWorld",
            "facts": [{"predicate": "exposes", "value": "BaseCamera"}],
            "runtime_observations": [{"symbols_preview": ["addEventListener"]}]
        }
        text = _topic_text(topic)
        self.assertIn("basecamera", text)
        self.assertIn("addeventlistener", text)


if __name__ == "__main__":
    unittest.main()
