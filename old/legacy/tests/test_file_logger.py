import tempfile
import threading
import unittest
from pathlib import Path

from ai_assistant.file_logger import FileLogger


class FileLoggerTests(unittest.TestCase):
    def test_appends_timestamped_utf8_messages(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "log.txt"
            logger = FileLogger(path)
            first = logger.write("Приложение запущено")
            logger.write("FULL SCAN\nПроход 1")
            content = path.read_text(encoding="utf-8")
            self.assertIn("Приложение запущено", content)
            self.assertIn("FULL SCAN", content)
            self.assertIn("Проход 1", content)
            self.assertTrue(first.startswith("["))
            self.assertEqual(len(content.splitlines()), 3)

    def test_concurrent_writes_are_not_interleaved(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "log.txt"
            logger = FileLogger(path)
            threads = [
                threading.Thread(target=logger.write, args=("message-%d" % i,))
                for i in range(40)
            ]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join()
            lines = path.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(lines), 40)
            self.assertEqual(len(set(lines)), 40)


if __name__ == "__main__":
    unittest.main()
