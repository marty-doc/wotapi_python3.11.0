"""Regression tests for generated WoT REPL module probes."""

import ast

from include.wotscaner_manager_tool import REPLTools


def _unwrap_exec(source):
    """Return the Python payload embedded in the REPL exec wrapper."""
    tree = ast.parse(source)
    assert len(tree.body) == 1
    call = tree.body[0].value
    assert isinstance(call, ast.Call)
    assert isinstance(call.func, ast.Name)
    assert call.func.id == "exec"
    assert len(call.args) == 1
    return ast.literal_eval(call.args[0])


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
    payload = _unwrap_exec(source)

    assert "__import__(_name, fromlist=['__name__'])" in payload
    assert "fromlist=['*']" not in payload
    assert "_import_error = repr(_exc)" in payload
    assert "_parent_imports = []" in payload
    assert "__import__(_parent, fromlist=['__name__'])" in payload
    assert "'missing_dependency': _missing_dependency" in payload
    assert "_dependency_available = False" in payload
    assert "sys.builtin_module_names" in payload
    assert "'dependency_available': _dependency_available" in payload
    assert "__import__(_missing_dependency, fromlist=['__name__'])" in payload
    assert "_dependency_import_probe_ok = True" in payload
    assert "_dependency_import_error = repr(_dependency_exc)" in payload
    assert "'dependency_import_probe_ok': _dependency_import_probe_ok" in payload
    assert "'dependency_import_error': _dependency_import_error" in payload
    assert "'parent_import_errors': _parent_import_errors" in payload
    assert "'import_error': _import_error" in payload
    assert "'found': _module is not None" in payload
    compile(payload, "<module_namespace_page_probe>", "exec")
