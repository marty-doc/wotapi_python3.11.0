"""Regression tests for Level 6 late-import class classification."""

from include.repl_deep_probes import deep_targets_page_probe


def test_deep_class_probe_distinguishes_unavailable_reasons():
    source = deep_targets_page_probe([
        {"kind": "class", "module": "pkg.not_loaded", "name": "Thing",
         "target": "pkg.not_loaded.Thing"},
        {"kind": "class", "module": "pkg.loaded", "name": "Missing",
         "target": "pkg.loaded.Missing"},
    ])

    assert "_reason = 'module_not_loaded'" in source
    assert "_reason = 'symbol_not_found'" in source
    assert "_reason = 'not_class'" in source
    assert "'module_loaded': _module_loaded" in source
    assert "'symbol_found': _symbol_found" in source
    assert "'is_class': _is_class" in source
    assert "'reason': _reason" in source


def test_deep_class_probe_keeps_python27_old_style_class_support():
    source = deep_targets_page_probe([
        {"kind": "class", "module": "legacy_module", "name": "Legacy",
         "target": "legacy_module.Legacy"},
    ])

    assert "type(_obj).__name__ == 'classobj'" in source
