import tempfile
import unittest
from pathlib import Path

from ai_assistant.source_resolver import SourceReferenceResolver


class SourceReferenceResolverTests(unittest.TestCase):
    def test_resolves_runtime_relative_path_under_reference_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "reference"
            target = root / "scripts" / "common" / "bwdeprecations.py"
            target.parent.mkdir(parents=True)
            target.write_text(
                "def before():\\n    pass\\n\\n"
                "def MouseTargettingMatrix():\\n    return 1\\n",
                encoding="utf-8",
            )
            resolver = SourceReferenceResolver(root)
            result = resolver.resolve(
                "scripts/common/bwdeprecations.py",
                "MouseTargettingMatrix", 4,
            )
            self.assertEqual(result["status"], "matched")
            self.assertEqual(result["match_kind"], "exact")
            self.assertTrue(result["definition_found"])
            self.assertIn("def MouseTargettingMatrix", result["definition_source"])
            self.assertIn("return 1", result["definition_source"])

    def test_resolves_unique_suffix_when_runtime_prefix_differs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "reference"
            target = root / "scripts" / "common" / "bwdeprecations.py"
            target.parent.mkdir(parents=True)
            target.write_text("def stime():\\n    return 0\\n", encoding="utf-8")
            result = SourceReferenceResolver(root).resolve(
                "C:/game/scripts/common/bwdeprecations.py", "stime", 1
            )
            self.assertEqual(result["status"], "matched")

    def test_reports_ambiguous_basename_instead_of_guessing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "reference"
            for folder in ("scripts/common", "scripts/client"):
                target = root / folder / "same.py"
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("def f():\\n    pass\\n", encoding="utf-8")
            result = SourceReferenceResolver(root).resolve("other/same.py", "f")
            self.assertEqual(result["status"], "ambiguous")

    def test_rejects_parent_traversal(self):
        result = SourceReferenceResolver("reference").resolve("../outside.py", "f")
        self.assertEqual(result["status"], "invalid_path")


if __name__ == "__main__":
    unittest.main()
