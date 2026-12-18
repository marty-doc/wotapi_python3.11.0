import unittest

from ai_assistant.discovery import rank_observed_modules, graph_summary


class CatalogStub:
    available = True
    modules = {
        "BigWorld": {"imports": ["helpers"], "imported_by_count": 4,
                     "symbols": [{"name": "callback"}]},
        "helpers": {"imports": ["constants"], "imported_by_count": 20,
                    "symbols": [{"name": "helper"}]},
        "constants": {"imports": [], "imported_by_count": 80, "symbols": []},
        "not_loaded": {"imports": [], "imported_by_count": 999,
                       "symbols": [{"name": "danger"}]},
    }


class DiscoveryTests(unittest.TestCase):
    def test_only_live_observed_names_are_returned(self):
        observed = ["helpers", "constants", "BigWorld"]
        ranked = rank_observed_modules(observed, CatalogStub())
        self.assertEqual(set(ranked), set(observed))
        self.assertNotIn("not_loaded", ranked)
        self.assertLess(ranked.index("constants"), ranked.index("helpers"))

    def test_graph_summary_reports_catalog_coverage(self):
        result = graph_summary(["BigWorld", "missing"], CatalogStub())
        self.assertEqual(result["observed_modules"], 2)
        self.assertEqual(result["catalog_matches"], 1)
        self.assertIn("only", result["scope"])


if __name__ == "__main__":
    unittest.main()
