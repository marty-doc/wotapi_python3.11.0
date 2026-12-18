"""Create a separate deduplicated snapshot; never modify the source."""
from __future__ import annotations
import argparse,hashlib,json,os,shutil,tempfile
from pathlib import Path
LEVELS=("lvl1_executable","lvl2_native_engine","lvl3_python_runtime","lvl4_python_client","lvl5_data_resources")
LIMIT=48000000
def sha(p):
 h=hashlib.sha256()
 with p.open("rb") as f:
  for b in iter(lambda:f.read(1048576),b""):h.update(b)
 return h.hexdigest()
def compact(source,output):
 source,output=Path(source).resolve(),Path(output).resolve()
 if not source.is_dir():raise FileNotFoundError(source)
 if output.exists():raise FileExistsError("Choose a new destination")
 output.parent.mkdir(parents=True,exist_ok=True);stage=Path(tempfile.mkdtemp(prefix=".compact_",dir=str(output.parent)))
 mapping={};files=[];total=0
 try:
  for level in LEVELS:
   unique={}
   for f in sorted((source/level).glob("evidence_*.jsonl")):
    with f.open(encoding="utf-8") as stream:
     for n,line in enumerate(stream,1):
      if not line.endswith("\n"):raise ValueError("Incomplete JSONL: %s:%d"%(f,n))
      row=json.loads(line)
      if not isinstance(row,dict) or not isinstance(row.get("id"),str):raise ValueError("Invalid evidence row")
      h=hashlib.sha256((row.get("level","")+"\0"+row.get("source","")+"\0"+row.get("response","")).encode()).hexdigest()
      if row.get("content_hash") and row["content_hash"]!=h:raise ValueError("Content hash mismatch: "+row["id"])
      if h not in unique:unique[h]=row
      mapping[row["id"]]={"content_hash":h,"canonical_id":unique[h]["id"],
       "level":row.get("level"),"created_utc":row.get("created_utc"),"source":row.get("source")}
   total+=len(unique);dest=stage/level;dest.mkdir(parents=True,exist_ok=True)
   n=1;buf=[];size=0
   for row in unique.values():
    data=(json.dumps(row,ensure_ascii=False,sort_keys=True)+"\n").encode()
    if len(data)>LIMIT:raise ValueError("Oversized record")
    if buf and size+len(data)>LIMIT:
     name="evidence_%06d.jsonl"%n;p=dest/name;p.write_bytes(b"".join(buf))
     files.append({"path":(Path(level)/name).as_posix(),"bytes":p.stat().st_size,"sha256":sha(p)})
     n+=1
     if n>2:raise RuntimeError("Two-segment quota exceeded: "+level)
     buf=[];size=0
    buf.append(data);size+=len(data)
   if buf:
    name="evidence_%06d.jsonl"%n;p=dest/name;p.write_bytes(b"".join(buf))
    files.append({"path":(Path(level)/name).as_posix(),"bytes":p.stat().st_size,"sha256":sha(p)})
  mp=stage/"deduplication_map.json";mp.write_text(json.dumps(mapping,ensure_ascii=True,sort_keys=True)+"\n",encoding="utf-8")
  manifest={"schema_version":1,"original_ids":len(mapping),"unique_records":total,"files":files,"deduplication_map_sha256":sha(mp)}
  (stage/"compaction_manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
  os.replace(str(stage),str(output));return manifest
 except Exception:shutil.rmtree(stage,ignore_errors=True);raise
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("--source",default="wotdata");p.add_argument("--output",required=True);a=p.parse_args()
 r=compact(a.source,a.output);print("Snapshot: %d IDs, %d unique records"%(r["original_ids"],r["unique_records"]))
if __name__=="__main__":main()
