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
    assert "__import__(_missing_dependency, fromlist=['__name__'])" not in payload
    assert "_import_failure_kind = 'unresolved_import_name'" in payload
    assert "'import_failure_kind': _import_failure_kind" in payload
    assert "_import_resolution_hint = 'possible_python2_implicit_relative_import'" in payload
    assert "'import_resolution_hint': _import_resolution_hint" in payload
    assert "'package_context': '.'.join(_parts[:-1])" in payload
    assert "'parent_import_errors': _parent_import_errors" in payload
    assert "'import_error': _import_error" in payload
    assert "'found': _module is not None" in payload
    compile(payload, "<module_namespace_page_probe>", "exec")


def test_module_import_context_probe_does_not_import_targets():
    source = REPLTools().module_import_context_probe([
        "gui.customization.processors.CurrentVehicle",
        "gui.impl.gen.view_models.views.lobby.customization.customization_cart.frameworks",
    ])
    outer_payload = _unwrap_exec(source)
    outer_tree = ast.parse(outer_payload)
    nested_exec = next(
        node for node in ast.walk(outer_tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "exec"
    )
    payload = ast.literal_eval(nested_exec.args[0])

    assert "import sys, imp, re" in payload
    assert "imp.find_module(_parts[-1], _path)" in payload
    assert "importlib.import_module" not in payload
    assert "'source_path': None" in payload
    assert "_file.read(12000)" in payload
    assert "_stripped.startswith('import ')" in payload
    assert "_stripped.startswith('from ')" in payload
    compile(payload, "<module_import_context_probe>", "exec")
    assert "import imp" in payload
    assert "imp.find_module(_parts[-1], _path)" in payload
    assert "importlib.import_module" not in payload
    assert "'source_path': None" in payload
    assert "_file.read(12000)" in payload
    assert "_stripped.startswith('import ')" in payload
    assert "_stripped.startswith('from ')" in payload
    compile(payload, "<module_import_context_probe>", "exec")
