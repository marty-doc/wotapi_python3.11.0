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


def test_module_namespace_probe_imports_exact_module_when_missing():
    source = REPLTools().module_namespace_page_probe(
        "example.package.module", offset=0, limit=200)

    assert "__import__(_name, fromlist=['__name__'])" in source
    assert "fromlist=['*']" not in source
    assert "_import_error = repr(_exc)" in source
    assert "_parent_imports = []" in source
    assert "__import__(_parent, fromlist=['__name__'])" in source
    assert "'missing_dependency': _missing_dependency" in source
    assert "'parent_import_errors': _parent_import_errors" in source
    assert "'import_error': _import_error" in source
    assert "'found': _module is not None" in source
    compile(source, "<module_namespace_page_probe>", "exec")
