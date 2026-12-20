"""Bounded, allowlisted REPL inspection helpers; model output is never executable."""
from __future__ import annotations
import ast, json, re, time
_PART=re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
MAX_MODULES=None
MAX_MODULE_INSPECTIONS=None
BATCH_SIZE=8
MAX_DISCOVERED_MODULES=5000
MAX_SYMBOLS=None
BATCH_MARKER="WOT_BATCH_JSON:"

def valid_module_name(name):
 return isinstance(name,str) and bool(name) and all(_PART.match(part) for part in name.split("."))
def parse_inventory_result(response,limit=MAX_MODULES):
 text=(response or "").strip()
 if not text or text=="OK": raise ValueError("Empty module inventory response from REPL")
 if text.startswith("[None, None") or text == "[None]":
  raise ValueError("REPL returned None-only expression results instead of the module inventory object; package-path discovery may have expanded an unbounded side-effect list or stdout capture returned expression values")
 data=None; errors=[]
 for parser in (json.loads,ast.literal_eval):
  try: data=parser(text); break
  except (SyntaxError,ValueError,TypeError) as exc: errors.append(str(exc))
 if not isinstance(data,dict):
  raise ValueError("Invalid module inventory response: "+"; ".join(errors)+"; raw response="+repr(text[:500]))
 values=data.get("loaded_module_names")
 if not isinstance(values,(list,tuple)): raise ValueError("Missing loaded_module_names in module inventory")
 result=[]; seen=set()
 for name in values:
  if valid_module_name(name) and name not in seen: seen.add(name); result.append(name)
 total=len(result)
 if limit is not None: limit=max(1,int(limit))
 discovered = []
 for name in data.get("discovered_module_names", []):
  if valid_module_name(name) and name not in discovered: discovered.append(name)
 discovered_total = len(discovered)
 candidates = data.get("module_candidates", [])
 if not isinstance(candidates, list): candidates = []
 candidates_total = len(candidates)
 builtin = []
 for name in data.get("builtin_module_names", []):
  if valid_module_name(name) and name not in builtin: builtin.append(name)
 return {"names":result if limit is None else result[:limit],"total_count":total,"truncated":(limit is not None and total>limit),"limit":limit,
  "builtin_names":builtin[:limit],"builtin_total_count":len(builtin),
  "builtin_field_present":("builtin_module_names" in data or "builtin_names" in data),
  "builtin_truncated":(limit is not None and len(builtin)>limit),
  "discovered_names":discovered[:min(limit,MAX_DISCOVERED_MODULES) if limit is not None else MAX_DISCOVERED_MODULES],"discovered_total_count":discovered_total,
  "discovery_truncated":(discovered_total>MAX_DISCOVERED_MODULES or (limit is not None and discovered_total>limit)),
  "module_candidates":candidates[:MAX_DISCOVERED_MODULES],"module_candidates_total_count":candidates_total,
  "module_candidates_truncated":candidates_total>MAX_DISCOVERED_MODULES}
def parse_inventory(response): return parse_inventory_result(response)["names"]
def prioritize_modules(names):
 exact=("BigWorld","ResMgr","Math","GUI","Keys","InputHandler","WorldEditor","Vehicle","Avatar","Account","PlayerEvents","sys","inspect","types","gc","traceback","dis","pydoc","logging","threading","weakref","collections","json","ast","pkgutil","code")
 prefixes=("BigWorld.","ResMgr.","gui.","helpers.","vehicle.","account.","battle.","lobby.","messenger.","items.","constants.","debug.","PlayerEvents.")
 ranks={name:i for i,name in enumerate(exact)}
 def rank(name):
  if name in ranks:return (0,ranks[name],name.lower())
  if any(name.startswith(p) for p in prefixes):return (1,0,name.lower())
  return (2,0,name.lower())
 return sorted(set(n for n in names if valid_module_name(n)),key=rank)

def build_batch_source(names):
    """Build a Python 2.7-compatible expression-only inspection command."""
    if not isinstance(names, (list, tuple)) or not names or len(names) > BATCH_SIZE:
        raise ValueError("Invalid module batch size")
    clean = []
    for name in names:
        if not valid_module_name(name):
            raise ValueError("Unsafe module name")
        if name not in clean:
            clean.append(name)
    literal = json.dumps(clean, ensure_ascii=True, separators=(",", ":"))
    # Keep the payload expression-only: legacy REPL wrappers sometimes compile
    # input in eval mode, where compound statements such as def are rejected.
    return (
        "import sys, types, json; "
        "_wot_names=" + literal + "; "
        "_wot_class_types=(type,getattr(types,'ClassType',type)); "
        "_wot_pairs=[(n,sys.modules.get(n)) for n in _wot_names]; "
        "_wot_rows=[{'module':n,"
        "'status':('not_loaded' if m is None else ('ok' if isinstance(m,types.ModuleType) else 'non_module')),"
        "'count':(len(getattr(m,'__dict__',{}) or {}) if isinstance(m,types.ModuleType) else 0),"
        "'symbols':(sorted([k for k in (getattr(m,'__dict__',{}) or {}).keys() if isinstance(k,str)])[:] if isinstance(m,types.ModuleType) else []),"
        "'details':[{'name':k,'kind':type(v).__name__,"
        "'bases':([getattr(b,'__name__','?') for b in (getattr(v,'__bases__',()) or ())] if isinstance(v,_wot_class_types) else []),"
        "'members':(sorted([x for x in (getattr(v,'__dict__',{}) or {}).keys() if isinstance(x,str)]) if isinstance(v,_wot_class_types) else []),"
        "'mro':([getattr(c,'__name__','?') for c in getattr(v,'__mro__',())] if isinstance(v,_wot_class_types) else []),"
        "'doc':((getattr(v,'__doc__',None) or '') if callable(v) else ''),"
        "'member_details':[{'name':mk,'kind':type(mv).__name__,'callable':callable(mv),"
        "'doc':((getattr(mv,'__doc__',None) or '') if callable(mv) else ''),"
        "'is_property':isinstance(mv,property),"
        "'getter':(bool(getattr(mv,'fget',None)) if isinstance(mv,property) else False),"
        "'setter':(bool(getattr(mv,'fset',None)) if isinstance(mv,property) else False),"
        "'getter_type':(type(getattr(mv,'fget',None)).__name__ if isinstance(mv,property) and getattr(mv,'fget',None) is not None else None),"
        "'setter_type':(type(getattr(mv,'fset',None)).__name__ if isinstance(mv,property) and getattr(mv,'fset',None) is not None else None),"
        "'filename':(getattr(getattr(mv,'func_code',None),'co_filename',None) if isinstance(mv,types.FunctionType) else None),"
        "'firstlineno':(getattr(getattr(mv,'func_code',None),'co_firstlineno',None) if isinstance(mv,types.FunctionType) else None),"
        "'argcount':(getattr(getattr(mv,'func_code',None),'co_argcount',None) if isinstance(mv,types.FunctionType) else None),"
        "'args':(list(getattr(getattr(mv,'func_code',None),'co_varnames',())[:getattr(getattr(mv,'func_code',None),'co_argcount',0)]) if isinstance(mv,types.FunctionType) else [])} "
        "for mk in (sorted([x for x in (getattr(v,'__dict__',{}) or {}).keys() if isinstance(x,str)]) if isinstance(v,_wot_class_types) else []) "
        "for mv in [(getattr(v,'__dict__',{}) or {}).get(mk)]],"
        "'argcount':(getattr(getattr(v,'func_code',None),'co_argcount',None) if isinstance(v,types.FunctionType) else None),"
        "'args':(list(getattr(getattr(v,'func_code',None),'co_varnames',())[:getattr(getattr(v,'func_code',None),'co_argcount',0)]) if isinstance(v,types.FunctionType) else []),'filename':(getattr(getattr(v,'func_code',None),'co_filename',None) if isinstance(v,types.FunctionType) else None),'firstlineno':(getattr(getattr(v,'func_code',None),'co_firstlineno',None) if isinstance(v,types.FunctionType) else None),'code_names':(list(getattr(getattr(v,'func_code',None),'co_names',())) if isinstance(v,types.FunctionType) else []),'code_varnames':(list(getattr(getattr(v,'func_code',None),'co_varnames',())) if isinstance(v,types.FunctionType) else []),'code_freevars':(list(getattr(getattr(v,'func_code',None),'co_freevars',())) if isinstance(v,types.FunctionType) else []),'code_cellvars':(list(getattr(getattr(v,'func_code',None),'co_cellvars',())) if isinstance(v,types.FunctionType) else []),'code_flags':(getattr(getattr(v,'func_code',None),'co_flags',None) if isinstance(v,types.FunctionType) else None),'code_nlocals':(getattr(getattr(v,'func_code',None),'co_nlocals',None) if isinstance(v,types.FunctionType) else None),'code_stacksize':(getattr(getattr(v,'func_code',None),'co_stacksize',None) if isinstance(v,types.FunctionType) else None),'bytecode_length':(len(getattr(getattr(v,'func_code',None),'co_code','')) if isinstance(v,types.FunctionType) else None),'doc':((getattr(v,'__doc__',None) or '') if isinstance(v,types.FunctionType) else '')}"
        " for k in (sorted([x for x in (getattr(m,'__dict__',{}) or {}).keys() if isinstance(x,str)])[:] if isinstance(m,types.ModuleType) else []) "
        "for v in [(getattr(m,'__dict__',{}) or {}).get(k)] "
        "if isinstance(m,types.ModuleType)]} for n,m in _wot_pairs]; "
        "print('%s'+json.dumps(_wot_rows,ensure_ascii=True))"
    ) % BATCH_MARKER

def build_shallow_batch_source(names):
    """Build a Python 2.7 module inventory without class/member introspection."""
    if not isinstance(names, (list, tuple)) or not names or len(names) > BATCH_SIZE:
        raise ValueError("Invalid shallow module batch size")
    clean = []
    for name in names:
        if not valid_module_name(name):
            raise ValueError("Unsafe module name")
        if name not in clean:
            clean.append(name)
    literal = json.dumps(clean, ensure_ascii=True, separators=(",", ":"))
    return (
        "import sys, types, json; "
        "_wot_names=" + literal + "; "
        "_wot_shallow=True; "
        "_wot_rows=[{'module':n,"
        "'status':('not_loaded' if m is None else ('ok' if isinstance(m,types.ModuleType) else 'non_module')),"
        "'count':(len(dir(m)) if isinstance(m,types.ModuleType) else 0),"
        "'symbols':(sorted([k for k in dir(m) if isinstance(k,str)])[:] if isinstance(m,types.ModuleType) else []),"
        "'details':[]} for n in _wot_names for m in [sys.modules.get(n)]]; "
        "print('%s'+json.dumps(_wot_rows,ensure_ascii=True))"
    ) % BATCH_MARKER


def parse_batch(response,requested):
 text=(response or "").strip()
 if not text or text=="OK": raise ValueError("Empty module batch response from REPL")
 marker_at=text.rfind(BATCH_MARKER)
 if marker_at<0: raise ValueError("REPL output does not contain %s; raw response=%r"%(BATCH_MARKER,text[:800]))
 payload=text[marker_at+len(BATCH_MARKER):].strip()
 try: rows=json.loads(payload)
 except (TypeError,ValueError) as exc: raise ValueError("Invalid JSON after %s: %s; raw response=%r"%(BATCH_MARKER,str(exc),payload[:800]))
 if not isinstance(rows,list): raise ValueError("Module batch response is not a list")
 allowed=set(requested); result=[]; seen=set()
 for row in rows:
  if not isinstance(row,dict):continue
  name=row.get("module")
  if not isinstance(name,str) or name not in allowed or name in seen:continue
  seen.add(name); symbols=row.get("symbols",[])
  if not isinstance(symbols,list):symbols=[]
  details=row.get("details",[])
  if not isinstance(details,list):details=[]
  status=row.get("status","unavailable")
  if status not in ("ok","not_loaded","non_module","inspection_error"):status="unavailable"
  try:count=max(0,int(row.get("count",0)))
  except (TypeError,ValueError):count=0
  safe_details=[]
  for item in details:
   if not isinstance(item,dict):continue
   detail={}
   for key in ("name","kind","filename","doc"):
    value=item.get(key)
    if isinstance(value,str):detail[key]=value
   for key in ("argcount","firstlineno","code_flags","code_nlocals","code_stacksize","bytecode_length"):
    value=item.get(key)
    if isinstance(value,int):detail[key]=value
   for key in ("args","code_names","code_varnames","code_freevars","code_cellvars","bases","members","mro"):
    value=item.get(key)
    if isinstance(value,list):
     detail[key]=[x for x in value if isinstance(x,str)]
   children=item.get("member_details",[])
   if isinstance(children,list):
    safe_children=[]
    for child in children:
     if not isinstance(child,dict) or not isinstance(child.get("name"),str):continue
     clean={"name":child["name"],"kind":str(child.get("kind","")),
      "callable":bool(child.get("callable",False)),
      "is_property":bool(child.get("is_property",False)),
      "getter":bool(child.get("getter",False)),"setter":bool(child.get("setter",False)),
      "doc":str(child.get("doc","")),
      "getter_type":str(child.get("getter_type") or ""),
      "setter_type":str(child.get("setter_type") or "")}
     if isinstance(child.get("filename"),str):clean["filename"]=child["filename"]
     for key in ("firstlineno","argcount"):
      if isinstance(child.get(key),int):clean[key]=child[key]
     args=child.get("args",[])
     if isinstance(args,list):clean["args"]=[x for x in args if isinstance(x,str)]
     safe_children.append(clean)
    detail["member_details"]=safe_children
   safe_details.append(detail)
  safe_row={"module":name,"status":status,"count":count,
   "symbols":[x for x in symbols if isinstance(x,str)],
   "details":safe_details}
  if status=="inspection_error":
   error=row.get("error")
   if isinstance(error,str):safe_row["error"]=error[:2000]
  result.append(safe_row)
 return result

def choose_batch(ollama,model,pending,log=None,catalog=None):
 candidates=list(pending)
 if not candidates:return []
 if ollama is None:return candidates[:BATCH_SIZE]
 context = catalog.planner_context(candidates) if catalog is not None else candidates
 prompt=("Choose up to %d exact module names from the observed allowlist. Return JSON object with key modules. "
  "Use static source metadata only as a prioritization hint; live REPL must verify runtime claims. "
  "Do not create code, commands or names. Prioritize engine/runtime/client API and highly connected modules.\n"%BATCH_SIZE+
  json.dumps(context,ensure_ascii=True))
 started=time.monotonic()
 try:
  raw=ollama.chat(model,"You are a planner. Select only names from the allowlist; never generate code.",prompt,format="json")
  parsed=json.loads(raw); values=parsed.get("modules",[]) if isinstance(parsed,dict) else []
  result=[]
  for name in values:
   if isinstance(name,str) and name in candidates and name not in result:result.append(name)
   if len(result)==BATCH_SIZE:break
  elapsed=time.monotonic()-started
  if result:
   if log:log("AI planner: selected %d/%d modules in %.1f sec; this planner is used once per FULL SCAN."%(len(result),BATCH_SIZE,elapsed))
   return result
  if log:log("AI planner returned no valid names after %.1f sec; deterministic fallback is active."%elapsed)
 except Exception as exc:
  elapsed=time.monotonic()-started
  if log:log("AI planner failed after %.1f sec (%s); deterministic fallback is active."%(elapsed,str(exc)))
 return candidates[:BATCH_SIZE]
