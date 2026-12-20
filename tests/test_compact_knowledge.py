import json, tempfile, unittest
from pathlib import Path
from tools.compact_knowledge import compact
class CompactionTests(unittest.TestCase):
 def test_dedup_preserves_all_ids_and_source(self):
  with tempfile.TemporaryDirectory() as tmp:
   src=Path(tmp)/"source"; folder=src/"lvl1_executable";folder.mkdir(parents=True)
   rows=[{"id":"a","level":"lvl1_executable","source":"probe","response":"same"},{"id":"b","level":"lvl1_executable","source":"probe","response":"same"}]
   (folder/"evidence_000001.jsonl").write_text("".join(json.dumps(x)+"\n" for x in rows),encoding="utf-8")
   out=Path(tmp)/"snapshot"; result=compact(src,out)
   mapping=json.loads((out/"deduplication_map.json").read_text())
   self.assertEqual((result["original_ids"],result["unique_records"]),(2,1))
   self.assertEqual(mapping["b"]["canonical_id"],"a")
   self.assertEqual(len((out/"lvl1_executable"/"evidence_000001.jsonl").read_text().splitlines()),1)
   self.assertTrue((folder/"evidence_000001.jsonl").exists())
if __name__=="__main__":unittest.main()
