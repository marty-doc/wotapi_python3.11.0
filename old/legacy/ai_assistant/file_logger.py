"""Thread-safe append-only text logger with bounded archive rotation."""
from __future__ import annotations

import threading
from datetime import datetime
from pathlib import Path


class FileLogger:
    def __init__(self, path, max_bytes=5_000_000, backups=5):
        self.path = Path(path)
        self.max_bytes = max(256_000, int(max_bytes))
        self.backups = max(1, min(int(backups), 20))
        self._lock = threading.Lock()

    def _rotate(self):
        try:
            if not self.path.exists() or self.path.stat().st_size < self.max_bytes:
                return
            oldest = self.path.with_name(self.path.name + ".%d" % self.backups)
            if oldest.exists():
                oldest.unlink()
            for index in range(self.backups - 1, 0, -1):
                source = self.path.with_name(self.path.name + ".%d" % index)
                if source.exists():
                    source.replace(self.path.with_name(self.path.name + ".%d" % (index + 1)))
            self.path.replace(self.path.with_name(self.path.name + ".1"))
        except OSError:
            # Logging must never interrupt the application.
            pass

    def write(self, message):
        timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
        lines = str(message).splitlines() or [""]
        formatted = "\n".join("[%s] %s" % (timestamp, line) for line in lines)
        try:
            with self._lock:
                self.path.parent.mkdir(parents=True, exist_ok=True)
                self._rotate()
                with self.path.open("a", encoding="utf-8", newline="\n") as stream:
                    stream.write(formatted + "\n")
                    stream.flush()
        except OSError as exc:
            formatted += "\n[LOG FILE ERROR] %s" % exc
        return formatted
