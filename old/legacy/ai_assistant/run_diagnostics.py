"""Structured run diagnostics, stage timing and bounded event-log rotation."""
from __future__ import annotations

import json
import os
import threading
import time
import traceback
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

from .diagnostics import process_memory_bytes


def process_cpu_seconds():
    try:
        import psutil
        times = psutil.Process().cpu_times()
        return float(times.user + times.system)
    except ImportError:
        pass
    except Exception:
        return None
    try:
        import resource
        usage = resource.getrusage(resource.RUSAGE_SELF)
        return float(usage.ru_utime + usage.ru_stime)
    except Exception:
        return None


class DiagnosticManager:
    def __init__(self, root, log=None, max_event_bytes=10_000_000, backups=4):
        self.root = Path(root)
        self.directory = self.root / "diagnostics"
        self.directory.mkdir(parents=True, exist_ok=True)
        self.events_path = self.directory / "events.jsonl"
        self.max_event_bytes = max(256_000, int(max_event_bytes))
        self.backups = max(1, min(int(backups), 20))
        self.log = log or (lambda message: None)
        self._lock = threading.RLock()
        self._local = threading.local()
        self._runs = {}

    @staticmethod
    def _utc():
        return datetime.now(timezone.utc).isoformat(timespec="milliseconds")

    def _rotate(self):
        try:
            if not self.events_path.exists() or self.events_path.stat().st_size < self.max_event_bytes:
                return
            oldest = self.directory / ("events.%d.jsonl" % self.backups)
            if oldest.exists():
                oldest.unlink()
            for index in range(self.backups - 1, 0, -1):
                source = self.directory / ("events.%d.jsonl" % index)
                if source.exists():
                    source.replace(self.directory / ("events.%d.jsonl" % (index + 1)))
            self.events_path.replace(self.directory / "events.1.jsonl")
        except OSError as exc:
            self.log("DIAGNOSTICS_ROTATION_WARNING: %s" % exc)

    def event(self, event, **details):
        record = {"timestamp_utc": self._utc(), "event": str(event)}
        run_id = getattr(self._local, "run_id", None)
        if run_id:
            record["run_id"] = run_id
        record.update(details)
        try:
            encoded = json.dumps(record, ensure_ascii=False, sort_keys=True, default=str) + "\n"
            with self._lock:
                self._rotate()
                with self.events_path.open("a", encoding="utf-8", newline="\n") as stream:
                    stream.write(encoded)
                    stream.flush()
                active = self._runs.get(run_id) if run_id else None
                if active is not None:
                    active["events"].append(record)
        except OSError as exc:
            self.log("DIAGNOSTICS_WRITE_WARNING: %s" % exc)
        return record

    def start_run(self, name):
        run_id = uuid.uuid4().hex
        self._local.run_id = run_id
        before = process_memory_bytes()
        run = {"run_id": run_id, "name": str(name), "started_utc": self._utc(),
               "started_monotonic": time.perf_counter(), "memory_start_bytes": before,
               "cpu_start_seconds": process_cpu_seconds(),
               "events": [], "status": "running"}
        with self._lock:
            self._runs[run_id] = run
        self.event("RUN_START", name=str(name), memory_bytes=before)
        return run_id

    @contextmanager
    def stage(self, name, **metadata):
        started = time.perf_counter()
        before = process_memory_bytes()
        self.event("STAGE_START", stage=str(name), memory_bytes=before, **metadata)
        try:
            yield
        except Exception as exc:
            elapsed = time.perf_counter() - started
            after = process_memory_bytes()
            self.event("STAGE_ERROR", stage=str(name), duration_sec=round(elapsed, 4),
                       memory_bytes=after, memory_delta_bytes=(after-before if after is not None and before is not None else None),
                       error_type=type(exc).__name__, error=str(exc)[:1000],
                       traceback=traceback.format_exc()[-12000:], **metadata)
            raise
        else:
            elapsed = time.perf_counter() - started
            after = process_memory_bytes()
            self.event("STAGE_END", stage=str(name), duration_sec=round(elapsed, 4),
                       memory_bytes=after, memory_delta_bytes=(after-before if after is not None and before is not None else None),
                       **metadata)

    def finish_run(self, run_id, status, **details):
        # Keep the run registered until RUN_END is appended so the final event
        # is included in both the JSONL stream and the per-run report.
        with self._lock:
            run = self._runs.get(run_id)
        if run is None:
            return
        details = dict(details)
        # The GUI task summary also supplies duration_sec. Preserve it under a
        # distinct name; the diagnostic run's measured duration is authoritative.
        task_duration = details.pop("duration_sec", None)
        ended = self._utc()
        elapsed = round(time.perf_counter() - run["started_monotonic"], 4)
        after = process_memory_bytes()
        cpu_after = process_cpu_seconds()
        cpu_before = run.get("cpu_start_seconds")
        cpu_seconds = (cpu_after-cpu_before if cpu_after is not None and cpu_before is not None else None)
        run.update({"ended_utc": ended, "duration_sec": elapsed, "status": str(status),
                    "cpu_seconds": cpu_seconds,
                    "memory_end_bytes": after,
                    "memory_delta_bytes": (after-run["memory_start_bytes"] if after is not None and run["memory_start_bytes"] is not None else None),
                    "summary": dict(details, task_duration_sec=task_duration)
                               if task_duration is not None else details})
        run.pop("started_monotonic", None)
        run.pop("cpu_start_seconds", None)
        self.event("RUN_END", status=str(status), duration_sec=elapsed,
                   task_duration_sec=task_duration, cpu_seconds=cpu_seconds, **details)
        with self._lock:
            self._runs.pop(run_id, None)
        run["events"] = list(run["events"])
        payload = json.dumps(run, ensure_ascii=False, indent=2, default=str) + "\n"
        target = self.directory / "last_run.json"
        temp = target.with_suffix(".json.tmp")
        try:
            temp.write_text(payload, encoding="utf-8")
            os.replace(str(temp), str(target))
            lines = ["# Последний диагностический запуск", "", "- ID: %s" % run_id,
                     "- Задача: %s" % run["name"], "- Статус: %s" % status,
                     "- Начало (UTC): %s" % run["started_utc"], "- Завершение (UTC): %s" % ended,
                     "- Длительность: %.3f сек." % elapsed,
                     "- RSS в начале: %s" % run["memory_start_bytes"],
                     "- RSS в конце: %s" % after,
                     "- Изменение RSS: %s" % run["memory_delta_bytes"], "",
                     "## Этапы"]
            for item in run["events"]:
                if item.get("event") in ("STAGE_END", "STAGE_ERROR"):
                    lines.append("- %s — %s — %s сек." % (
                        item.get("stage"), item.get("event"),
                        item.get("duration_sec", "n/a")))
            lines += ["", "## Итог", "", json.dumps(details, ensure_ascii=False, indent=2, default=str)]
            md = self.directory / "last_run.md"
            md_tmp = md.with_suffix(".md.tmp")
            md_tmp.write_text("\n".join(lines) + "\n", encoding="utf-8")
            os.replace(str(md_tmp), str(md))
        except OSError as exc:
            self.log("DIAGNOSTICS_REPORT_WARNING: %s" % exc)
        if getattr(self._local, "run_id", None) == run_id:
            self._local.run_id = None
