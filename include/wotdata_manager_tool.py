"""Disk-first WOTDATA primitives; never load the whole knowledge base."""
import json, os, threading
from pathlib import Path
LEVELS=("lvl1_architecture","lvl2_components","lvl3_packages","lvl4_modules","lvl5_types","lvl6_members","lvl7_objects","lvl8_implementation")
INDEX_FILES=("index.json","index.jsonl","index.md")
class WOTDataTools:
 def __init__(self,root): self.root=Path(root); self.lock=threading.RLock()
 def initialize(self):
  self.root.mkdir(parents=True,exist_ok=True)
  for level in LEVELS:
   d=self.root/level; d.mkdir(parents=True,exist_ok=True)
   defaults={"index.json":json.dumps({"schema_version":1,"level":level,"records":0,"shards":[]},indent=2)+"\n","index.jsonl":"","index.md":"# "+level+"\n\nWOTDATA level index.\n"}
   for name,value in defaults.items():
    p=d/name
    if not p.exists(): p.write_text(value,encoding="utf-8")
  return list(LEVELS)
 def append_record(self,level,record,shard="records.jsonl"):
  if level not in LEVELS: raise ValueError("Unknown level")
  d=self.root/level; p=d/shard
  if p.parent!=d: raise ValueError("Shard must be in level directory")
  line=json.dumps(record,ensure_ascii=False,separators=(",",":"))
  with self.lock, p.open("a",encoding="utf-8") as f: f.write(line+"\n"); f.flush(); os.fsync(f.fileno())
  return str(p)
 def read_page(self,level,shard="records.jsonl",offset=0,limit=100):
  if level not in LEVELS or offset<0 or limit<1: raise ValueError("Invalid page request")
  p=self.root/level/shard
  if p.parent!=self.root/level or not p.exists(): return []
  result=[]
  with p.open(encoding="utf-8") as f:
   for i,line in enumerate(f):
    if i<offset: continue
    if len(result)>=limit: break
    try: result.append(json.loads(line))
    except ValueError: continue
  return result
 def counts(self):
  result={}
  for level in LEVELS:
   total=0
   for p in (self.root/level).glob("*.jsonl"):
    if p.name!="index.jsonl":
     with p.open(encoding="utf-8",errors="replace") as f: total+=sum(bool(x.strip()) for x in f)
   result[level]=total
  return result

 def _record_type(self,record):
  value=(record.get("type") or record.get("kind") or
         record.get("object_type") or record.get("category") or
         record.get("record_type") or "")
  if not value:
   if record.get("is_class") or "class" in record: value="Class"
   elif record.get("is_function") or "function" in record: value="Function"
   elif record.get("is_module") or "module" in record: value="Module"
   elif "method" in record: value="Method"
   elif "attribute" in record: value="Attribute"
   else: value="Other"
  value=str(value).strip()
  return value[:1].upper()+value[1:] if value else "Other"
 def _iter_records(self,level):
  if level not in LEVELS: raise ValueError("Unknown level")
  for p in sorted((self.root/level).glob("*.jsonl")):
   if p.name=="index.jsonl": continue
   with p.open(encoding="utf-8",errors="replace") as f:
    for line in f:
     if not line.strip(): continue
     try: record=json.loads(line)
     except ValueError: continue
     if isinstance(record,dict): yield record
 def group_counts(self,level):
  result={}
  for record in self._iter_records(level):
   kind=self._record_type(record)
   result[kind]=result.get(kind,0)+1
  return result
 def read_page_by_type(self,level,record_type,offset=0,limit=100):
  if offset<0 or limit<1: raise ValueError("Invalid page request")
  result=[]; skipped=0
  for record in self._iter_records(level):
   if self._record_type(record)!=record_type: continue
   if skipped<offset:
    skipped+=1; continue
   if len(result)>=limit: break
   result.append(record)
  return result
