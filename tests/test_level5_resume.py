"""Regression tests for Level 5 checkpoint resume decisions."""

from include.wotscaner_manager import (
    _level4_module_record_is_runtime_module,
    _level5_resume_module_sets,
)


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


def test_level5_resume_ignores_pages_for_non_module_candidates():
    saved = {
        "LateImportModuleNamespacePage": [
            {
                "status": "failed",
                "data": {
                    "module": "pkg.none_sentinel",
                    "found": False,
                    "import_error": "ImportError('No module named none_sentinel')",
                },
            },
            {
                "status": "inspected",
                "data": {
                    "module": "pkg.real_module",
                    "found": True,
                    "next_offset": None,
                },
            },
        ],
    }

    completed, failed = _level5_resume_module_sets(
        saved, eligible_modules={"pkg.real_module"})

    assert completed == {"pkg.real_module"}
    assert failed == set()


def test_level4_none_sentinel_is_not_a_runtime_module():
    assert not _level4_module_record_is_runtime_module({
        "import_ok": True,
        "was_loaded": True,
        "file": None,
        "path": None,
        "loader": "None",
    })


def test_level4_real_module_and_builtin_are_kept():
    assert _level4_module_record_is_runtime_module({
        "import_ok": True,
        "was_loaded": True,
        "file": "scripts/client/gui/example.pyc",
        "loader": "ResMgrImportLoader",
    })
    assert _level4_module_record_is_runtime_module({
        "import_ok": True,
        "was_loaded": True,
        "file": None,
        "loader": "<class 'BuiltinImporter'>",
    })
