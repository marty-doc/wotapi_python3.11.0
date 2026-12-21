import unittest
from unittest import mock

from ai_assistant import runtime_guard


class RuntimeGuardTests(unittest.TestCase):
    def test_current_runtime_is_supported(self):
        result = runtime_guard.validate_runtime()
        self.assertEqual(result["bits"], 64)
        self.assertEqual(result["python"].split(".")[:2], ["3", "11"])

    def test_rejects_non_311(self):
        with mock.patch.object(runtime_guard.sys, "version_info", (3, 12, 0)):
            with self.assertRaisesRegex(RuntimeError, "requires Python 3.11"):
                runtime_guard.validate_runtime()


if __name__ == "__main__":
    unittest.main()
