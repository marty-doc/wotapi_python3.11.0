"""Regression tests for bounded and observable Level 8 implementation scans."""

from pathlib import Path


def test_level8_implementation_batches_are_small_and_report_save_progress():
    source = Path("include/wotscaner_manager.py").read_text(encoding="utf-8")

    assert "for offset in range(0, len(loaded_names), 5):" in source
    assert "loaded_names[offset:offset + 5]" in source
    assert 'options.get("max_functions_per_batch", 300)' in source
    assert "function_index % 25 == 0 or function_index == len(functions)" in source
    assert "request started" in source
    assert "REPL %.1f s, saving %.1f s" in source


def test_level8_resume_keeps_completed_implementation_checkpoints():
    source = Path("include/wotscaner_manager.py").read_text(encoding="utf-8")

    assert 'saved_implementations.get("ImplementationInventory", [])' in source
    assert 'if not saved_data.get("truncated")' in source
    assert "completed_function_modules.update(" in source
