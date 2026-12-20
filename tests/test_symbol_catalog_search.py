import tempfile
import unittest
from pathlib import Path

from ai_assistant.knowledge_engine import KnowledgeEngine


class _NoOllama:
    def embed_many(self, *args, **kwargs):
        raise AssertionError("symbol catalog must not call Ollama")


class SymbolCatalogSearchTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        (root / "_index").mkdir()
        self.engine = KnowledgeEngine(root, _NoOllama(), "chat", "embed", lambda _msg: None)
        rows = [
            ("BigWorld.entity", "qualified_symbol"),
            ("BigWorld.player", "qualified_symbol"),
            ("Avatar.__init__", "qualified_symbol"),
            ("x.__getattribute__", "qualified_symbol"),
            ("S.capitalize", "qualified_symbol"),
            ("ResMgr.openSection", "qualified_symbol"),
        ]
        for name, kind in rows:
            self.engine.db.execute("INSERT INTO symbols(name,kind) VALUES(?,?)", (name, kind))
        self.engine.db.commit()

    def tearDown(self):
        self.engine.close()
        self.temp.cleanup()

    def test_default_hides_only_generic_receiver_noise(self):
        names = {row["name"] for row in self.engine.symbols(limit=100)}
        self.assertIn("BigWorld.entity", names)
        self.assertIn("Avatar.__init__", names)
        self.assertNotIn("x.__getattribute__", names)
        self.assertNotIn("S.capitalize", names)
        self.assertEqual(self.engine.symbol_count(), len(names))
        self.assertEqual(self.engine.symbol_count(include_noise=True), 6)

    def test_noise_can_be_shown_and_filtered_by_query(self):
        rows = self.engine.symbols(query="x.__", include_noise=True)
        self.assertEqual([row["name"] for row in rows], ["x.__getattribute__"])

    def test_search_treats_sql_wildcards_as_literal_symbol_characters(self):
        names = ("gui_items.py", "guiXitems.py", "name%literal", "nameXliteral")
        for name in names:
            self.engine.db.execute(
                "INSERT INTO symbols(name,kind) VALUES(?,?)",
                (name, "qualified_symbol"),
            )
        self.engine.db.commit()

        underscore_rows = self.engine.symbols(
            query="gui_", include_noise=True, limit=20
        )
        self.assertEqual([row["name"] for row in underscore_rows], ["gui_items.py"])
        self.assertEqual(
            self.engine.symbol_count(query="gui_", include_noise=True), 1
        )

        percent_rows = self.engine.symbols(
            query="name%", include_noise=True, limit=20
        )
        self.assertEqual([row["name"] for row in percent_rows], ["name%literal"])
        self.assertEqual(
            self.engine.symbol_count(query="name%", include_noise=True), 1
        )

    def test_category_filter_and_offset_pagination(self):
        protocols = self.engine.symbols(category="protocol", include_noise=True)
        self.assertEqual([row["name"] for row in protocols], ["Avatar.__init__", "x.__getattribute__"])
        first = self.engine.symbols(limit=2, offset=0, include_noise=True)
        second = self.engine.symbols(limit=2, offset=2, include_noise=True)
        self.assertEqual(len(first), 2)
        self.assertEqual(len(second), 2)
        self.assertTrue({row["name"] for row in first}.isdisjoint(
            {row["name"] for row in second}))


if __name__ == "__main__":
    unittest.main()
