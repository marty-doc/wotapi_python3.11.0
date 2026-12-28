"""Regression tests for generated WoT REPL module probes."""

from include.wotscaner_manager_tool import REPLTools


def test_scan_module_probe_builds_with_import_enabled():
    source = REPLTools().scan_module_probe(
        "example_module", import_if_needed=True)

    assert isinstance(source, str)
    assert "import_attempted" in source
    assert "elif True:" in source
    assert "bigworld_pyc_write_possible" in source


def test_scan_module_probe_builds_with_import_disabled():
    source = REPLTools().scan_module_probe(
        "example_module", import_if_needed=False)

    assert isinstance(source, str)
    assert "elif False:" in source
    assert "import_attempted" in source
