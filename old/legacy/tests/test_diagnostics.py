import unittest

from ai_assistant.diagnostics import process_memory_bytes


class DiagnosticsTests(unittest.TestCase):
    def test_memory_probe_is_non_negative_or_unavailable(self):
        value = process_memory_bytes()
        self.assertTrue(value is None or (isinstance(value, int) and value >= 0))


if __name__ == "__main__":
    unittest.main()
