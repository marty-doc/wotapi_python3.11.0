import tempfile
import unittest
from pathlib import Path

from ai_assistant.knowledge_engine import KnowledgeEngine


class FakeOllama:
    def embed_many(self, model, documents):
        return [[1.0, 0.0, 0.5] for _ in documents]


class FakeCatalog:
    available = True
    modules = {
        "Avatar": {"path":"client/Avatar.py","imports":["BigWorld"],"symbols":[{"kind":"class","name":"Avatar","bases":["Player"]}],"imported_by_count":4},
        "Vehicle": {"path":"client/Vehicle.py","imports":["BigWorld","Math"],"symbols":[{"kind":"class","name":"Vehicle","bases":[]}],"imported_by_count":8},
        "Account": {"path":"client/Account.py","imports":["BigWorld"],"symbols":[{"kind":"class","name":"Account","bases":[]}],"imported_by_count":2},
    }
    def describe(self, name):
        return self.modules.get(name)


class StaticCatalogEmbeddingTests(unittest.TestCase):
    def test_all_static_modules_are_embedded_in_cached_batches(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "_index").mkdir()
            engine = KnowledgeEngine(root, FakeOllama(), "qwen-test", "bge-test", lambda _msg: None)
            try:
                first = engine.index_reference_catalog(FakeCatalog(), modules_per_document=2)
                second = engine.index_reference_catalog(FakeCatalog(), modules_per_document=2)
                self.assertEqual(first, 2)
                self.assertEqual(second, 0)
                count = engine.db.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
                self.assertEqual(count, 2)
                content = engine.db.execute("SELECT content FROM chunks").fetchall()
                self.assertTrue(any("Avatar" in row[0] for row in content))
            finally:
                engine.close()

    def test_unavailable_catalog_is_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "_index").mkdir()
            engine = KnowledgeEngine(root, FakeOllama(), "qwen-test", "bge-test", lambda _msg: None)
            try:
                self.assertEqual(engine.index_reference_catalog(None), 0)
            finally:
                engine.close()


if __name__ == "__main__":
    unittest.main()
