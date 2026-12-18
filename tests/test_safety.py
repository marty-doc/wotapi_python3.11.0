import unittest

from ai_assistant.safety import SCAN_TEMPLATES, get_scan_template, validate_template


class ScanSafetyTests(unittest.TestCase):
    def test_every_level_has_a_fixed_template(self):
        self.assertEqual(len(SCAN_TEMPLATES), 5)
        for level, source in SCAN_TEMPLATES.items():
            self.assertEqual(get_scan_template(level), source)
            self.assertTrue(validate_template(level, source))

    def test_modified_template_is_rejected(self):
        level = next(iter(SCAN_TEMPLATES))
        with self.assertRaises(ValueError):
            validate_template(level, SCAN_TEMPLATES[level] + "; print('extra')")


if __name__ == "__main__":
    unittest.main()
