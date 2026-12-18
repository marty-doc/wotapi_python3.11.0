import json
import tempfile
import unittest
from pathlib import Path

from ai_assistant.run_diagnostics import DiagnosticManager


class DiagnosticManagerTests(unittest.TestCase):
    def test_run_writes_structured_events_and_atomic_reports(self):
        with tempfile.TemporaryDirectory() as folder:
            manager = DiagnosticManager(folder, max_event_bytes=256_000)
            run_id = manager.start_run("unit test")
            with manager.stage("sample_stage", item_count=3):
                pass
            manager.finish_run(run_id, "success", checked=3)
            root = Path(folder) / "diagnostics"
            report = json.loads((root / "last_run.json").read_text(encoding="utf-8"))
            self.assertEqual(report["run_id"], run_id)
            self.assertEqual(report["status"], "success")
            self.assertTrue(any(x.get("stage") == "sample_stage" and
                                x["event"] == "STAGE_END" for x in report["events"]))
            events = [json.loads(line) for line in
                      (root / "events.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertTrue(any(x["event"] == "RUN_START" for x in events))
            self.assertTrue(any(x["event"] == "STAGE_END" for x in events))
            self.assertTrue((root / "last_run.md").exists())

    def test_stage_error_is_recorded_and_reraised(self):
        with tempfile.TemporaryDirectory() as folder:
            manager = DiagnosticManager(folder)
            run_id = manager.start_run("failure")
            with self.assertRaisesRegex(ValueError, "expected"):
                with manager.stage("broken"):
                    raise ValueError("expected")
            manager.finish_run(run_id, "error")
            report = json.loads(((Path(folder) / "diagnostics") /
                                 "last_run.json").read_text(encoding="utf-8"))
            errors = [x for x in report["events"] if x["event"] == "STAGE_ERROR"]
            self.assertEqual(errors[0]["error_type"], "ValueError")
            self.assertIn("expected", errors[0]["error"])


    def test_finish_run_accepts_task_duration_without_duplicate_keyword(self):
        with tempfile.TemporaryDirectory() as folder:
            manager = DiagnosticManager(folder)
            run_id = manager.start_run("duration collision")
            manager.finish_run(run_id, "success", duration_sec=0.171,
                               memory_bytes=1234, memory_delta_bytes=100)
            root = Path(folder) / "diagnostics"
            report = json.loads((root / "last_run.json").read_text(encoding="utf-8"))
            self.assertEqual(report["summary"]["task_duration_sec"], 0.171)
            run_end = [x for x in report["events"] if x["event"] == "RUN_END"]
            self.assertEqual(len(run_end), 1)
            self.assertEqual(run_end[0]["task_duration_sec"], 0.171)
            self.assertIn("duration_sec", run_end[0])
            events = [json.loads(line) for line in
                      (root / "events.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertTrue(any(x["event"] == "RUN_END" and
                                x.get("task_duration_sec") == 0.171 for x in events))

if __name__ == "__main__":
    unittest.main()
