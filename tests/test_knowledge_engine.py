import json, sqlite3, tempfile, unittest
from pathlib import Path
from ai_assistant.knowledge_engine import KnowledgeEngine
class FakeOllama:
 def __init__(self):self.calls=0
 def chat(self,*a,**k):
  self.calls+=1
  return json.dumps({"summary":"evidence","facts":[{"subject":"BigWorld","predicate":"exposes","object":"Player","evidence_ids":["ev1"],"confidence":"verified","rationale":"direct"}],"subsystems":["engine"],"hypotheses":[],"unknowns":[],"next_research_questions":["inspect"]})
 def embed_many(self,m,docs):return [[1.0,0.0,0.0] for _ in docs]
 def embed(self,m,doc):return [1.0,0.0,0.0]
class Tests(unittest.TestCase):
 def test_hybrid_float32_and_incremental(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);(root/"_index").mkdir();ollama=FakeOllama()
   e=KnowledgeEngine(root,ollama,"qwen","bge",lambda x:None)
   rows=[{"id":"ev1","level":"lvl2_native_engine","source":"probe","response":"BigWorld exposes Player"}]
   self.assertEqual(e.analyze(rows)["facts"],1)
   self.assertEqual(e.db.execute("SELECT typeof(vector) FROM chunks").fetchone()[0],"blob")
   found=e.search("BigWorld");self.assertEqual(found[0]["evidence_ids"],["ev1"])
   self.assertEqual(e.analyze(rows)["skipped_unchanged"],1);self.assertEqual(ollama.calls,1);e.close()
 def test_analysis_pages_resume_after_restart(self):
  from ai_assistant.store import EvidenceStore
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp); (root/"_index").mkdir()
   store=EvidenceStore(root/"wotdata")
   for index in range(3):
    store.add("ev%d"%index,"lvl2_native_engine","probe","BigWorld exposes API%d"%index)
   engine=KnowledgeEngine(root/"wotdata",FakeOllama(),"qwen","bge",lambda x:None)
   first=engine.analyze_next_page(store,2)
   self.assertEqual(first["processed"],2)
   self.assertFalse(first["done"])
   cursor=first["cursor"]
   engine.close()
   engine=KnowledgeEngine(root/"wotdata",FakeOllama(),"qwen","bge",lambda x:None)
   second=engine.analyze_next_page(store,2)
   self.assertEqual(second["processed"],1)
   self.assertGreater(second["cursor"],cursor)
   done=engine.analyze_next_page(store,2)
   self.assertTrue(done["done"])
   self.assertEqual(done["processed"],0)
   engine.close()
   store.close()

 def test_symbol_catalog_indexes_existing_evidence_without_ollama_and_resumes(self):
  from ai_assistant.store import EvidenceStore
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp); (root/"_index").mkdir()
   store=EvidenceStore(root)
   for index in range(5):
    store.add("symbol-ev%d"%index,"lvl4_python_client","module-inspection:sample",
              "sample.Player%d exposes BigWorld.entity%d"%(index,index))
   engine=KnowledgeEngine(root,FakeOllama(),"qwen","bge",lambda x:None)
   first=engine.index_symbols_from_store(store,limit=2)
   self.assertEqual(first["processed"],2)
   self.assertFalse(first["done"])
   self.assertGreater(engine.db.execute("SELECT COUNT(*) FROM symbols").fetchone()[0],0)
   second=engine.index_symbols_from_store(store,limit=2)
   self.assertEqual(second["processed"],2)
   third=engine.index_symbols_from_store(store,limit=2)
   self.assertEqual(third["processed"],1)
   done=engine.index_symbols_from_store(store,limit=2)
   self.assertTrue(done["done"])
   self.assertEqual(engine.db.execute("SELECT COUNT(*) FROM symbol_evidence").fetchone()[0],10)
   self.assertEqual(engine.ollama.calls,0)
   engine.close()
   store.close()

 def test_analysis_logs_each_qwen_batch(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp); (root/"_index").mkdir(); messages=[]
   engine=KnowledgeEngine(root,FakeOllama(),"qwen","bge",messages.append)
   row={"id":"ev1","level":"lvl2_native_engine","source":"probe","response":"BigWorld exposes Player"}
   result=engine.analyze([row])
   progress=[x for x in messages if x.startswith("QWEN_PROGRESS")]
   self.assertEqual(len(progress),3)
   self.assertIn("status=requesting",progress[1])
   self.assertIn("status=completed",progress[2])
   self.assertEqual(result["chunks"],1)
   engine.close()

 def test_sqlite_index_can_be_used_by_serialized_worker_thread(self):
  import threading
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);(root/"_index").mkdir()
   engine=KnowledgeEngine(root,FakeOllama(),"qwen","bge",lambda x:None)
   errors=[]
   worker=threading.Thread(target=lambda: self._capture_worker_error(engine,errors))
   worker.start();worker.join()
   self.assertEqual(errors,[])
   engine.close()
 def _capture_worker_error(self,engine,errors):
  try: engine.symbols(limit=5)
  except Exception as exc: errors.append(exc)
 def test_static_reference_rows_are_never_analyzed_or_embedded(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);(root/"_index").mkdir();ollama=FakeOllama()
   engine=KnowledgeEngine(root,ollama,"qwen","bge",lambda x:None)
   result=engine.analyze([
    {"id":"static1","level":"lvl4_python_client",
     "source":"catalog-context:batch-1","response":"STATIC class Avatar"},
    {"id":"static2","level":"lvl4_python_client",
     "source":"python-source-module:Avatar","response":"def move(): pass"},
   ])
   self.assertEqual(result["chunks"],0)
   self.assertEqual(result["embedded"],0)
   self.assertEqual(ollama.calls,0)
   self.assertEqual(engine.db.execute("SELECT COUNT(*) FROM chunks").fetchone()[0],0)
   engine.close()

 def test_legacy_static_catalog_embeddings_are_removed_from_active_search(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);(root/"_index").mkdir();ollama=FakeOllama()
   engine=KnowledgeEngine(root,ollama,"qwen","bge",lambda x:None)
   engine._embed_new(["STATIC_WOT_CLIENT_CATALOG\\n{\\\"module\\\":\\\"Avatar\\\"}"])
   self.assertEqual(engine.db.execute("SELECT COUNT(*) FROM chunks").fetchone()[0],1)
   engine.close()
   engine=KnowledgeEngine(root,ollama,"qwen","bge",lambda x:None)
   self.assertEqual(engine.db.execute("SELECT COUNT(*) FROM chunks").fetchone()[0],0)
   engine.close()

 def test_facts_require_live_repl_evidence_and_legacy_generation_is_archived(self):
  from ai_assistant.store import EvidenceStore
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);(root/"_index").mkdir()
   store=EvidenceStore(root)
   store.add("repl-ev","lvl4_python_client","module-inspection:Avatar","{'module':'Avatar'}")
   path=root/"lvl4_python_client"/"evidence_000001.jsonl"
   legacy={"id":"static-ev","level":"lvl4_python_client",
           "created_utc":"2026-12-18T00:00:00+00:00",
           "source":"python-source-module:Avatar","response":"def move(): pass"}
   with path.open("a",encoding="utf-8") as stream: stream.write(json.dumps(legacy)+"\n")
   store.close()
   store=EvidenceStore(root)
   engine=KnowledgeEngine(root,FakeOllama(),"qwen","bge",lambda x:None)
   facts=[
    {"subject":"Avatar","predicate":"has","object":"runtime",
     "evidence_ids":["repl-ev"],"confidence":"verified","rationale":"REPL"},
    {"subject":"Avatar","predicate":"has","object":"static",
     "evidence_ids":["static-ev"],"confidence":"verified","rationale":"archive"},
    {"subject":"Avatar","predicate":"exposes","object":"move",
     "evidence_ids":["repl-ev","static-ev"],"confidence":"supported","rationale":"mixed"},
   ]
   engine.fact_store.replace_all(facts)
   filtered=engine._repl_only_facts(engine.fact_store.read_all())
   self.assertEqual([item["object"] for item in filtered],["runtime","move"])
   self.assertEqual(filtered[1]["evidence_ids"],["repl-ev"])
   engine._archive_filtered_fact_generation()
   archive=engine.fact_store.root/"_reference_only_archive"/"generation_000001"
   self.assertTrue(archive.is_dir())
   engine.close()
   store.close()

 def test_legacy_vectors_migrate(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);(root/"_index").mkdir();db=sqlite3.connect(str(root/"_index"/"semantic.sqlite3"))
   db.execute("CREATE TABLE chunks(id TEXT PRIMARY KEY,content TEXT NOT NULL,vector TEXT NOT NULL,model TEXT NOT NULL,created_utc TEXT NOT NULL)")
   db.execute("INSERT INTO chunks VALUES(?,?,?,?,?)",("old","text","[1.0,0.0]","bge","2026-01-01"));db.commit();db.close()
   e=KnowledgeEngine(root,FakeOllama(),"qwen","bge",lambda x:None)
   self.assertEqual(e.db.execute("SELECT typeof(vector),dimension FROM chunks").fetchone(),("blob",2));e.close()

 def test_level_filter_and_zero_norm_guard(self):
  from ai_assistant.knowledge_engine import _vector_blob
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp); (root/"_index").mkdir(); engine=KnowledgeEngine(root,FakeOllama(),"qwen","bge",lambda x:None,semantic_candidate_limit=100)
   rows=[{"id":"ev1","level":"lvl1_executable","source":"probe","response":"alpha executable"},
         {"id":"ev2","level":"lvl2_native_engine","source":"probe","response":"beta native engine"}]
   engine.analyze(rows)
   one=engine.search("alpha",8,"lvl1_executable"); two=engine.search("alpha",8,"lvl2_native_engine")
   self.assertTrue(one)
   self.assertTrue(all("ev2" not in item["evidence_ids"] for item in one))
   self.assertTrue(all("ev1" not in item["evidence_ids"] for item in two))
   with self.assertRaises(ValueError): _vector_blob([0.0,0.0])
   engine.close()

if __name__=="__main__":unittest.main()
