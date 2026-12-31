"""Regression tests for Level 5 checkpoint resume decisions."""

from include.wotscaner_manager import _level5_resume_module_sets


def test_level5_resume_skips_failed_namespace_pages():
    saved = {
        "LateImportModuleNamespacePage": [
            {
                "status": "inspected",
                "data": {
                    "module": "pkg.ready",
                    "found": True,
                    "next_offset": None,
                },
            },
            {
                "status": "failed",
                "data": {
                    "module": "pkg.broken",
                    "found": False,
                    "import_error": "ImportError('No module named dependency')",
                },
            },
        ],
    }

    completed, failed = _level5_resume_module_sets(saved)

    assert completed == {"pkg.ready"}
    assert failed == {"pkg.broken"}


def test_level5_resume_handles_empty_or_malformed_checkpoint_data():
    assert _level5_resume_module_sets(None) == (set(), set())
    assert _level5_resume_module_sets({}) == (set(), set())
    assert _level5_resume_module_sets({
        "LateImportModuleNamespacePage": [
            {"status": "failed", "data": None},
            {"status": "inspected", "data": "invalid"},
        ],
    }) == (set(), set())
