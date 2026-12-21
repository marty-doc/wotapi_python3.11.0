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
