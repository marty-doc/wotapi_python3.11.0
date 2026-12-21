import hashlib, json, tempfile, unittest
from pathlib import Path
from tools.inspect_knowledge import inspect

class InspectKnowledgeTests(unittest.TestCase):
 def test_streaming_integrity_report(self):
  with tempfile.TemporaryDirectory() as tmp:
   folder=Path(tmp)/"lvl1_executable"; folder.mkdir(parents=True)
   row={"id":"ev1","level":"lvl1_executable","source":"probe","response":"ok"}
   row["content_hash"]=hashlib.sha256(b"lvl1_executable\0probe\0ok").hexdigest()
   (folder/"evidence_000001.jsonl").write_text(json.dumps(row)+"\n",encoding="utf-8")
   report=inspect(tmp)
   self.assertEqual(report["total_records"],1)
   self.assertEqual(report["integrity_errors"],[])
if __name__ == "__main__": unittest.main()
