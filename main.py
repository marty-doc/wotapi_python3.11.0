from __future__ import annotations
import json
import threading
import subprocess
import traceback
from ai_assistant.runtime_guard import validate_runtime
from ai_assistant.file_logger import FileLogger
from ai_assistant.diagnostics import process_memory_bytes
from ai_assistant.run_diagnostics import DiagnosticManager
import sys
import tkinter as tk
from tkinter import ttk
from pathlib import Path
from ai_assistant.repl_client import REPLClient
from ai_assistant.ollama_client import OllamaClient
from ai_assistant.store import EvidenceStore
from ai_assistant.wotdata_manager import WOTDataManager
from ai_assistant.scanner import ScanCoordinator
from ai_assistant.knowledge_engine import KnowledgeEngine
from ai_assistant.client_reference import ClientReferenceCatalog
from ai_assistant.source_resolver import SourceReferenceResolver
from ai_assistant.knowledge_browser import open_knowledge_browser

BASE=Path(__file__).resolve().parent

class WoTBrowserApp:
 def __init__(self,root):
  self.root=root; self._closing=False; self._task_lock=threading.Lock()
  self.file_logger=FileLogger(BASE/"log.txt")
  self.diagnostics=DiagnosticManager(BASE/"logs",self.log)
  self._level_progress={}; self._level_status={}
  root.title("WoT API Browser — Python 3.11 AI Scanner"); root.geometry("1040x740")
  self.config=json.loads((BASE/"config.json").read_text(encoding="utf-8"))
  rc,oc,sc=self.config["repl"],self.config["ollama"],self.config["research"]
  self.repl=REPLClient(rc["host"],rc["port"],rc["timeout_seconds"],rc["connect_timeout_seconds"],rc["max_command_bytes"],rc["max_response_bytes"])
  self.ollama=OllamaClient(oc["base_url"],oc["timeout_seconds"])
  self.store=EvidenceStore(BASE/self.config["paths"]["knowledge_root"],sc["max_file_bytes"],sc["jsonl_shard_bytes"],sc["max_shards_per_level"])
  reference_path=BASE/self.config["paths"].get("client_reference_catalog","data/client_reference.json.gz")
  archive_path=BASE/self.config["paths"].get("client_source_archive","reference/scripts.zip")
  source_roots=self.config.get("paths",{}).get("client_source_roots",["reference"])
  self.client_reference=ClientReferenceCatalog(reference_path,archive_path,[BASE/p for p in source_roots])
  self.source_resolver=SourceReferenceResolver([BASE/p for p in source_roots],
   sc.get("max_source_file_bytes",4194304),sc.get("max_source_index_files",50000))
  self.repl.set_observer(self._log_repl_telemetry)
  self.scanner=ScanCoordinator(self.repl,self.store,self.log,None,
   source_resolver=None)
  self.wotdata=WOTDataManager(self.store,cache_records=64)
  self.scanner.set_diagnostics(self.diagnostics)
  self.knowledge=KnowledgeEngine(self.store.root,self.ollama,oc["chat_model"],oc["embedding_model"],self.log,sc["max_file_bytes"],sc["jsonl_shard_bytes"],sc["max_fact_shards"],sc["max_report_bytes"],
  sc.get("semantic_candidate_limit",5000),sc.get("hybrid_search",True))
  self._build(); root.protocol("WM_DELETE_WINDOW",self.close)

 def _build(self):
  outer=ttk.Frame(self.root,padding=12); outer.pack(fill="both",expand=True)
  ttk.Label(outer,text="WoT API Browser — автономный ИИ-исследователь",font=("Segoe UI",16,"bold")).pack(anchor="w")
  ttk.Label(outer,text="Python 3.11 x64 • Qwen2.5-Coder 3B • BGE-M3 • Read-only REPL").pack(anchor="w",pady=(2,12))
  conn=ttk.LabelFrame(outer,text="Подключения и автономное исследование",padding=8); conn.pack(fill="x")
  ttk.Button(conn,text="Проверить WoT REPL",command=self.test_repl).pack(side="left",padx=4)
  ttk.Button(conn,text="FULL SCAN — исследовать и построить базу знаний",command=self.run_full_scan).pack(side="left",padx=4)
  self.stop_button=ttk.Button(conn,text="Stop Scan",command=self.stop_scan,state="disabled")
  self.stop_button.pack(side="left",padx=4)
  ttk.Button(conn,text="Проверить Ollama / модели",command=self.test_ollama).pack(side="left",padx=4)
  scans=ttk.LabelFrame(outer,text="Исследование — пять уровней",padding=8); scans.pack(fill="x",pady=8)
  for item in self.config["scan_levels"]:
   row=ttk.Frame(scans); row.pack(fill="x",pady=3)
   ttk.Label(row,text=item["title"],width=54).pack(side="left")
   ttk.Button(row,text="Запустить",command=lambda key=item["id"]:self.run_scan(key),
    state=("normal" if item.get("enabled",True) else "disabled")).pack(side="left",padx=(0,8))
   progress=ttk.Progressbar(row,mode="indeterminate",length=115); progress.pack(side="left",padx=(0,8))
   state=tk.StringVar(value="Ожидание"); ttk.Label(row,textvariable=state,width=18).pack(side="left")
   self._level_progress[item["id"]]=progress; self._level_status[item["id"]]=state
  ttk.Label(scans,text="REPL выполняется последовательно. ИИ анализирует доказательства; его вывод не исполняется.").pack(anchor="w",pady=(8,0))
  ai=ttk.LabelFrame(outer,text="Семантический поиск и ИИ-анализ",padding=8); ai.pack(fill="x",pady=8)
  self.question=tk.StringVar(value="Какие подсистемы и API подтверждены последними исследованиями?")
  ttk.Entry(ai,textvariable=self.question).pack(side="left",fill="x",expand=True,padx=(0,6))
  ttk.Button(ai,text="Найти и анализировать",command=self.analyze).pack(side="left")
  self.search_level=tk.StringVar(value="Все уровни")
  ttk.Combobox(ai,textvariable=self.search_level,state="readonly",width=24,
   values=["Все уровни"]+[x["id"] for x in self.config["scan_levels"]]).pack(side="left",padx=6)
  nav=ttk.Frame(outer); nav.pack(fill="x",pady=(0,6))
  ttk.Button(nav,text="Load WOT DATA",command=self.load_wotdata).pack(side="left",padx=3)
  ttk.Button(nav,text="Состояние хранилища",command=self.show_storage_status).pack(side="left",padx=3)
  ttk.Button(nav,text="ИИ: следующая порция",command=self.run_analysis_batch).pack(side="left",padx=3)
  ttk.Button(nav,text="Каталог символов",command=self.show_symbol_catalog).pack(side="left",padx=3)
  ttk.Button(nav,text="Обозреватель базы знаний",command=self.open_knowledge_browser).pack(side="left",padx=3)
  self.status=tk.StringVar(value="Готово. Сначала проверь подключения.")
  ttk.Label(outer,textvariable=self.status).pack(anchor="w",pady=(8,4))
  self.output=tk.Text(outer,wrap="word",height=20,state="disabled",font=("Consolas",9)); self.output.pack(fill="both",expand=True)
  self.log("Приложение запущено. Хранилище: "+str(self.store.root))
  ref=self.client_reference.summary()
  self.log("Каталог исходников ZIP: %s; модулей: %d"%("доступен" if ref["available"] else "не собран",ref["module_count"]))
  if ref.get("error"):self.log("Каталог ZIP: "+ref["error"])
  source_roots=[str(p) for p in self.source_resolver.roots if p.is_dir()]
  self.log("Локальные исходники для разрешения co_filename: "+(", ".join(source_roots) if source_roots else "папка reference пока не найдена"))

 def _post_ui(self,callback):
  if self._closing:return
  try:self.root.after(0,callback)
  except tk.TclError:pass
 def log(self,message):
  formatted=self.file_logger.write(message)
  # Keep the complete diagnostic in the file log, but bound GUI rendering.
  # Large REPL transcripts must never be inserted wholesale into Tk Text.
  gui_text=formatted
  max_message_chars=8000
  if len(gui_text)>max_message_chars:
   gui_text=gui_text[:max_message_chars]+"\n[GUI: запись сокращена; полный текст сохранён в log.txt]"
  def append():
   if self._closing:return
   try:
    self.output.configure(state="normal")
    self.output.insert("end",gui_text+"\n")
    line_count=int(self.output.index("end-1c").split(".")[0])
    if line_count>2500:
     self.output.delete("1.0","%d.0"%(line_count-2000))
    self.output.see("end"); self.output.configure(state="disabled")
   except tk.TclError:pass
  if threading.current_thread() is threading.main_thread():append()
  else:self._post_ui(append)
 def _log_repl_telemetry(self,event,details):
  fields=" ".join("%s=%s"%(key,value) for key,value in sorted(details.items()))
  self.log("REPL_%s %s"%(event,fields))

 def _set_level_state(self,key,state,running=False):
  if key not in self._level_status:return
  self._level_status[key].set(state); bar=self._level_progress[key]
  bar.start(12) if running else bar.stop()
 def stop_scan(self):
  event=getattr(self,"_active_cancel_event",None)
  if event is not None:
   event.set()
   self.status.set("Остановка запрошена — ожидаю завершения текущей REPL-команды...")
   self.log("STOP_SCAN_REQUESTED: текущая REPL-команда будет сохранена; новые команды не отправляются.")
   self.stop_button.configure(state="disabled")
 def _background(self,label,callback,level_id=None,cancellable=False):
  if self._closing:return
  if not self._task_lock.acquire(False):
   self.status.set("Другая задача уже выполняется.")
   if level_id:self._set_level_state(level_id,"Занято")
   return
  self.status.set(label)
  cancel_event=threading.Event() if cancellable else None
  if cancellable:
   self._active_cancel_event=cancel_event
   self.scanner.set_cancel_event(cancel_event)
   self.stop_button.configure(state="normal")
  if level_id:self._set_level_state(level_id,"Выполняется",True)
  def worker():
   import time
   started=time.perf_counter(); before=process_memory_bytes()
   # Heartbeats use Tk's existing event loop instead of creating a second
   # background thread for every task. This matters on constrained systems
   # where thread creation itself can fail during long scans.
   heartbeat_stop=threading.Event()
   def heartbeat():
    if heartbeat_stop.is_set() or self._closing:return
    self.log("TASK_HEARTBEAT name=%s elapsed_sec=%.1f worker_alive=true; текущая операция ещё не вернула управление."%
             (label,time.perf_counter()-started))
    try:
     self.root.after(15000,heartbeat)
    except tk.TclError:
     pass
   self._post_ui(heartbeat)
   run_id=self.diagnostics.start_run(label)
   outcome="success"; summary={}
   self.log("TASK_START name=%s memory_bytes=%s run_id=%s"%(label,"unknown" if before is None else before,run_id))
   try:
    with self.diagnostics.stage("background_task", task=label):
     result=callback()
    elapsed=time.perf_counter()-started; after=process_memory_bytes()
    delta="unknown" if before is None or after is None else str(after-before)
    summary={"duration_sec":round(elapsed,3),"memory_bytes":after,"memory_delta_bytes":delta}
    self.log("TASK_END name=%s duration_sec=%.3f memory_bytes=%s memory_delta_bytes=%s"%(label,elapsed,"unknown" if after is None else after,delta))
    stopped=(cancel_event is not None and cancel_event.is_set()) or (isinstance(result,str) and result.startswith("Остановлено"))
    self._post_ui(lambda:self.status.set("Остановлено" if stopped else "Готово"))
    if level_id:self._post_ui(lambda:self._set_level_state(level_id,"Остановлено" if stopped else "Готово"))
    if result:self.log(result)
   except Exception as exc:
    outcome="error"
    summary={"error_type":type(exc).__name__,"error":str(exc)[:1000]}
    elapsed=time.perf_counter()-started; after=process_memory_bytes()
    self.log("TASK_ERROR name=%s duration_sec=%.3f memory_bytes=%s"%(label,elapsed,"unknown" if after is None else after))
    message=str(exc); self.log("ОШИБКА: "+message+"\n"+traceback.format_exc())
    self._post_ui(lambda msg=message:self.status.set("Ошибка: "+msg))
    if level_id:self._post_ui(lambda:self._set_level_state(level_id,"Ошибка"))
   finally:
    heartbeat_stop.set()
    self.diagnostics.finish_run(run_id,outcome,**summary)
    if cancellable:
     self.scanner.set_cancel_event(None)
     self._active_cancel_event=None
     self._post_ui(lambda:self.stop_button.configure(state="disabled"))
    self._task_lock.release()
  try:threading.Thread(target=worker,name="wot-ai-task",daemon=True).start()
  except RuntimeError:
   if cancellable:
    self.scanner.set_cancel_event(None)
    self._active_cancel_event=None
    self.stop_button.configure(state="disabled")
   self._task_lock.release()
   if level_id:self._set_level_state(level_id,"Не запущено")
   raise
 def test_repl(self):self._background("Проверка WoT REPL...",self.scanner.test_connection)
 def test_ollama(self):
  def check():
   data=self.ollama.tags(); names=sorted(x.get("name","") for x in data.get("models",[]) if isinstance(x,dict))
   running=self.ollama.running().get("models",[])
   self.log("Ollama доступна. Модели: "+(", ".join(names) or "не найдены"))
   self.log("Загружено в памяти Ollama: "+(", ".join(x.get("name","") for x in running) or "нет"))
   return "Проверка Ollama завершена."
  self._background("Проверка Ollama и загруженных моделей...",check)
 def _ensure_client_reference_catalog(self):
  paths=self.config.get("paths",{})
  archive=BASE/paths.get("client_source_archive","reference/scripts.zip")
  output=BASE/paths.get("client_reference_catalog","data/client_reference.json.gz")
  if self.client_reference.available and self.client_reference.is_current():
   self.log("Локальный каталог reference/ актуален; повторная индексация не требуется.")
   return
  if self.client_reference.available:
   self.log("Источники reference/ изменились; пересобираю производный каталог.")
  if not archive.is_file():
   roots=[str(p) for p in self.source_resolver.roots if p.is_dir()]
   self.log("ZIP-каталог не собран: архив не найден (%s). Прямое разрешение REPL co_filename продолжает работать по корням: %s."%
    (archive, ", ".join(roots) if roots else "нет доступных reference roots"))
   return
  builder=BASE/"tools"/"build_reference_catalog.py"
  if not builder.is_file():
   self.log("Каталог reference не собран: отсутствует безопасный builder (%s)."%builder)
   return
  output.parent.mkdir(parents=True,exist_ok=True)
  roots=[BASE/p for p in paths.get("client_source_roots",["reference"])]
  command=[sys.executable,str(builder),str(archive),str(output)]
  for root in roots:
   command.extend(["--root",str(root)])
  self.log("Строю единый статический каталог reference/: Python-модули, импорты, контракты и ресурсы; исходники не исполняются...")
  try:
   completed=subprocess.run(command,
    stdout=subprocess.PIPE,stderr=subprocess.STDOUT,universal_newlines=True,
    timeout=900,check=False)
   if completed.stdout:
    for line in completed.stdout.splitlines():self.log("CATALOG: "+line)
   if completed.returncode:
    self.log("CATALOG WARNING: builder завершился с кодом %d; продолжаю без каталога."%completed.returncode)
    return
   catalog=ClientReferenceCatalog(output,archive,roots)
   if not catalog.available:
    self.log("CATALOG WARNING: созданный каталог не загрузился: "+str(catalog.error))
    return
   self.client_reference=catalog
   self.scanner.catalog=catalog
   summary=catalog.summary()
   self.log("Каталог reference готов: %d модулей (%d из распакованного дерева); ресурсов: %d; корни: %s"%(summary["module_count"],catalog.data.get("directory_module_count",0),summary["resource_count"],json.dumps(summary["roots"],ensure_ascii=True)))
  except Exception as exc:
   self.log("CATALOG WARNING: не удалось построить каталог (%s); FULL SCAN продолжится без него."%str(exc))

 def run_full_scan(self):
  def work():
   self._ensure_client_reference_catalog()
   model=self.config["ollama"]["chat_model"]
   research=self.config['research']
   self.scanner.set_level_callback(
    lambda key,state,running:self._post_ui(
     lambda key=key,state=state,running=running:self._set_level_state(key,state,running)))
   result=self.scanner.full_scan(
    self.ollama,model,research.get('max_autonomous_passes_per_click',5),
    controlled_imports=research.get('controlled_imports_enabled',False),
    max_controlled_imports=research.get('max_controlled_imports_per_click',50),
    refresh_inventory=research.get('refresh_inventory_after_import',True))
   self.log("REPL-исследование: статус %s; проверено=%d; unavailable=%d; not_loaded=%d; pending=%d."%
    (result["status"],result["modules_inspected"],result["modules_unavailable"],
     result["modules_not_loaded"],result["uninspected_modules"]))
   failure_summary=result.get("failure_summary",{})
   if failure_summary.get("total"):
    self.log("FULL SCAN DIAGNOSTICS: "+json.dumps(failure_summary,ensure_ascii=True,sort_keys=True))
   self.log("Базовое REPL-исследование: "+result["status"])
   self.log("KNOWLEDGE POLICY: only REPL responses are analyzed or embedded; scripts.zip is a local hint source and is never indexed as knowledge.")
   if self.config["research"].get("ai_analysis_after_scan",True):
    rows=self.store.recent(1000)
    try:
     self.log("AI_STAGE_START name=qwen_analysis_and_embedding evidence_records=%d"%len(rows))
     with self.diagnostics.stage("qwen_analysis_and_embedding", evidence_count=len(rows)):
      ai=self.knowledge.analyze(rows)
     self.log("AI_STAGE_END name=qwen_analysis_and_embedding chunks=%d facts=%d new_embeddings=%d skipped_unchanged=%d"%
      (ai["chunks"],ai["facts"],ai["embedded"],ai.get("skipped_unchanged",0)))
    except Exception as exc:
     self.log("AI_STAGE_ERROR name=qwen_analysis_and_embedding error=%s; REPL evidence сохранены."%str(exc))
   else:
    self.log("AI_STAGE_SKIPPED name=qwen_analysis_and_embedding reason=disabled_by_config; REPL evidence сохранены.")
   try:
    self.log("AI_STAGE_START name=readable_knowledge_export")
    with self.diagnostics.stage("readable_knowledge_export"):
     self.knowledge.export_readable()
    self.log("AI_STAGE_END name=readable_knowledge_export")
   except Exception as exc:
    self.log("AI_STAGE_ERROR name=readable_knowledge_export error=%s; REPL evidence и факты сохранены."%str(exc))
   if result["status"]=="stopped":
    return "Остановлено. Полученные данные сохранены; при следующем запуске сканер продолжит с последней контрольной точки. Исследовано модулей: %d; осталось: %d."%(result["modules_inspected"],result["uninspected_modules"])
   return "FULL SCAN завершён. Статус: %s. Проверено: %d; unavailable: %d; not_loaded: %d; осталось: %d."%(result["status"],result["modules_inspected"],result["modules_unavailable"],result["modules_not_loaded"],result["uninspected_modules"])
  self._background("FULL SCAN: полное REPL discovery и сохранение доказательств...",work,cancellable=True)
 def run_scan(self,key):
  self._background("Сканирование "+key+"...",lambda:self.scanner.scan_level(key),level_id=key,cancellable=True)
 def run_analysis_batch(self):
  batch_size=self.config["research"].get("ai_analysis_batch_records",25)
  def work():
   self.log("AI_BATCH_START records_limit=%d"%batch_size)
   with self.diagnostics.stage("bounded_qwen_analysis",record_limit=batch_size):
    result=self.knowledge.analyze_next_page(self.store,batch_size)
   if result["processed"]:
    self.log("AI_BATCH_END processed=%d qwen_chunks=%d facts=%d embeddings=%d cursor=%d"%
     (result["processed"],result["chunks"],result["facts"],result["embedded"],result["cursor"]))
    try:
     self.knowledge.export_readable()
    except Exception as exc:
     self.log("AI_BATCH_EXPORT_WARNING error=%s"%str(exc))
    return "ИИ обработал очередную порцию: %d записей. Для продолжения нажми кнопку ещё раз."%result["processed"]
   self.log("AI_BATCH_END status=complete cursor=%d"%result["cursor"])
   return "Все сохранённые доказательства на текущий момент обработаны ИИ."
  self._background("ИИ-анализ: следующая ограниченная порция доказательств...",work)
 def analyze(self):
  question=self.question.get().strip()
  selected=self.search_level.get()
  def work():
   with self.diagnostics.stage("hybrid_retrieval", level=selected):
    matches=self.knowledge.search(question,8,None if selected=="Все уровни" else selected)
   context=[{"score":round(x["score"],4),"evidence":x["content"][:3500]} for x in matches]
   rows=self.store.recent(30,level=None if selected=="Все уровни" else selected)
   if not rows and not context:return "Нет сохранённых доказательств."
   prompt=("Вопрос: "+question+"\nСемантически найденные доказательства:\n"+
    json.dumps(context,ensure_ascii=False)+"\nПоследние наблюдения:\n"+
    json.dumps([{"id":r["id"],"level":r["level"],"source":r["source"],"response":r["response"][:2000]} for r in rows],ensure_ascii=False)+
    "\nРаздели подтверждённые факты, гипотезы и пробелы. Всегда указывай evidence IDs. Не создавай команды или исполняемый код.")
   with self.diagnostics.stage("qwen_answer_generation"):
    answer=self.ollama.chat(self.config["ollama"]["chat_model"],
     "Ты аналитик архитектуры WoT. Используй только предоставленные доказательства; не выдумывай.",
     prompt,options=self.config["ollama"].get("chat_options"))
   self.log("ИИ-анализ с BGE retrieval:\n"+answer); return "Семантический поиск и ИИ-анализ завершены."
  self._background("BGE-M3 ищет контекст; Qwen анализирует доказательства...",work)
 def load_wotdata(self):
  """Load only compact level counts; payloads are fetched on explicit selection."""
  try:
   overview=self.wotdata.overview()
   lines=["WOTDATA overview — payloads are not loaded:"]
   for item in overview["levels"]:
    lines.append("%s (%d)"%(item["id"],item["records"]))
   if overview["legacy_levels"]:
    lines.append("Legacy evidence buckets (preserved):")
    for key,count in sorted(overview["legacy_levels"].items()):
     lines.append("%s (%d)"%(key,count))
   lines.append("Total indexed records: %d"%overview["total_records"])
   self.log("\n".join(lines))
   self.status.set("WOTDATA: загружена только сводка; подробности читаются по запросу.")
  except Exception as exc:
   self.log("WOTDATA_LOAD_ERROR: %s\n%s"%(str(exc),traceback.format_exc()))
   self.status.set("Ошибка чтения индекса WOTDATA; подробности в log.txt.")

 def show_storage_status(self):
  def work():
   stats=self.store.stats()
   lines=["ХРАНИЛИЩЕ: "+str(self.store.root),"Всего записей: %d"%stats["records"],
    "Уникальных содержимых: %d"%stats["unique_contents"],"Общий объём: %d байт"%stats["total_bytes"],""]
   for level,data in sorted(stats["levels"].items()):
    lines.append("%s — %d сегм.; %d байт"%(level,data["files"],data["bytes"]))
   self.log("\n".join(lines))
   return "Сводка хранилища готова."
  self._background("Чтение статистики хранилища...",work)
 def open_knowledge_browser(self):
  """Open the shared, read-only five-level knowledge tree."""
  knowledge_dir=self.store.root/"knowledge"
  open_knowledge_browser(self.root,knowledge_dir)

 def show_symbol_catalog(self):
  def work():
   total=0
   while True:
    result=self.knowledge.index_symbols_from_store(self.store,limit=100)
    total+=result["processed"]
    if total and (total%1000==0 or result["done"]):
     self.log("SYMBOL_INDEX_PROGRESS processed=%d cursor=%d symbols=%d done=%s"%
              (total,result["cursor"],result["symbols"],result["done"]))
    if result["done"]:
     break
   count=self.knowledge.symbol_count(include_noise=True)
   visible=self.knowledge.symbol_count()
   self.log("КАТАЛОГ СИМВОЛОВ: всего %d; без типового шума %d. Индекс готов."%(count,visible))
   self._post_ui(self._open_symbol_catalog)
   return "Каталог символов готов: %d записей (%d без типового шума); новых доказательств обработано: %d."%(count,visible,total)
  self._background("Построение каталога символов из REPL-доказательств...",work)

 def _open_symbol_catalog(self):
  window=tk.Toplevel(self.root); window.title("Каталог символов WoT — поиск по REPL-доказательствам")
  window.geometry("900x620")
  controls=ttk.Frame(window,padding=8); controls.pack(fill="x")
  query=tk.StringVar(); category=tk.StringVar(value="all"); include_noise=tk.BooleanVar(value=False)
  ttk.Label(controls,text="Поиск:").pack(side="left")
  entry=ttk.Entry(controls,textvariable=query,width=34); entry.pack(side="left",padx=5)
  ttk.Label(controls,text="Тип:").pack(side="left",padx=(8,2))
  ttk.Combobox(controls,textvariable=category,state="readonly",width=16,
   values=("all","member","protocol")).pack(side="left")
  ttk.Checkbutton(controls,text="Показать типовой шум",variable=include_noise).pack(side="left",padx=8)
  count_label=ttk.Label(window,text="",padding=(10,0)); count_label.pack(anchor="w")
  body=ttk.Frame(window,padding=(8,4)); body.pack(fill="both",expand=True)
  columns=("name","kind","evidence")
  table=ttk.Treeview(body,columns=columns,show="headings",height=20)
  table.heading("name",text="Символ"); table.heading("kind",text="Категория")
  table.heading("evidence",text="Доказательства")
  table.column("name",width=600,anchor="w"); table.column("kind",width=130,anchor="center")
  table.column("evidence",width=110,anchor="e")
  scroll=ttk.Scrollbar(body,orient="vertical",command=table.yview)
  table.configure(yscrollcommand=scroll.set); table.pack(side="left",fill="both",expand=True)
  scroll.pack(side="right",fill="y")
  footer=ttk.Frame(window,padding=8); footer.pack(fill="x")
  page={"offset":0,"limit":200}
  def refresh():
   needle=query.get().strip(); kind=category.get(); noisy=include_noise.get()
   total=self.knowledge.symbol_count(needle,kind,noisy)
   page["offset"]=min(page["offset"],max(0,total-page["limit"]))
   rows=self.knowledge.symbols(needle,page["limit"],page["offset"],kind,noisy)
   table.delete(*table.get_children())
   for row in rows:
    name=row["name"]
    item_kind=("protocol" if name.rsplit(".",1)[-1].startswith("__") and name.rsplit(".",1)[-1].endswith("__")
               else "member")
    table.insert("","end",values=(name,item_kind,row["evidence_count"]))
   first=page["offset"]+1 if total else 0
   last=page["offset"]+len(rows)
   count_label.configure(text="Найдено: %d | Показано: %d–%d | Страница: %d"%
                         (total,first,last,page["offset"]//page["limit"]+1))
   previous.configure(state=("normal" if page["offset"] else "disabled"))
   following.configure(state=("normal" if last<total else "disabled"))
  def previous_page():
   page["offset"]=max(0,page["offset"]-page["limit"]); refresh()
  def next_page():
   page["offset"]+=page["limit"]; refresh()
  previous=ttk.Button(footer,text="Назад",command=previous_page); previous.pack(side="left")
  following=ttk.Button(footer,text="Далее",command=next_page); following.pack(side="left",padx=5)
  ttk.Label(footer,text="Поиск выполняется по всему SQLite-каталогу; исходные JSONL не изменяются.").pack(side="right")
  query.trace_add("write",lambda *_:refresh())
  category.trace_add("write",lambda *_:refresh())
  include_noise.trace_add("write",lambda *_:refresh())
  refresh(); entry.focus_set()
 def close(self):
  if self._closing:return
  self._closing=True; self._finish_close()
 def _finish_close(self):
  if not self._task_lock.acquire(False):
   try:self.root.after(150,self._finish_close)
   except tk.TclError:pass
   return
  self._task_lock.release()
  try:
   self.repl.close(); self.knowledge.close(); self.store.close()
  finally:self.root.destroy()
def main():
 boot_logger=FileLogger(BASE/"log.txt")
 def report_exception(kind,value,tb):
  boot_logger.write("UNHANDLED_EXCEPTION %s: %s\\n%s"%(getattr(kind,"__name__",str(kind)),value,"".join(traceback.format_exception(kind,value,tb))))
 sys.excepthook=report_exception
 if hasattr(threading,"excepthook"):
  def thread_exception(args):
   report_exception(args.exc_type,args.exc_value,args.exc_traceback)
   boot_logger.write("THREAD_EXCEPTION thread=%s"%getattr(args.thread,"name","unknown"))
  threading.excepthook=thread_exception
 boot_logger.write("APP_BOOT python=%s platform=%s"%(sys.version.split()[0],sys.platform))
 try:
  validate_runtime()
  root=tk.Tk(); WoTBrowserApp(root); root.mainloop()
 except Exception as exc:
  boot_logger.write("APP_FATAL: %s\\n%s"%(exc,traceback.format_exc()))
  raise
if __name__=="__main__":main()
