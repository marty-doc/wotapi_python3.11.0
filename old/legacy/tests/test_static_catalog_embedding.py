"""Regression tests for the REPL-only knowledge boundary.

The static client catalog is a local discovery hint, not knowledge evidence.
"""
import tempfile
import unittest
from pathlib import Path

from ai_assistant.knowledge_engine import KnowledgeEngine


class FakeOllama:
    def embed_many(self, model, documents):
        return [[1.0, 0.0, 0.5] for _ in documents]


class StaticCatalogPolicyTests(unittest.TestCase):
    def test_static_catalog_has_no_knowledge_embedding_entry_point(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "_index").mkdir()
            engine = KnowledgeEngine(root, FakeOllama(), "qwen-test", "bge-test",
                                     lambda _msg: None)
            try:
                self.assertFalse(hasattr(engine, "index_reference_catalog"))
            finally:
                engine.close()


if __name__ == "__main__":
    unittest.main()
