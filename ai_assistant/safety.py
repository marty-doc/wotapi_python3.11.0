"""Fixed reviewed REPL templates. Model-generated source is never executed."""
from __future__ import annotations
import hashlib

# Python 2.7-compatible expression-only probe. It inspects loaded native module
# dictionaries and class metadata; it never invokes an exported API.
_NATIVE_ENGINE_PROBE = (
    "import sys, types, json; "
    "_wot_native_names=('BigWorld','ResMgr','Math','GUI','Keys','WorldEditor'); "
    "_wot_classes=(type,getattr(types,'ClassType',type)); "
    "_wot_modules=[(n,sys.modules.get(n)) for n in _wot_native_names]; "
    "_wot_rows=[{'module':n,'loaded':isinstance(m,types.ModuleType),"
    "'file':(getattr(m,'__file__',None) if isinstance(m,types.ModuleType) else None),'module_type':(type(m).__name__ if m is not None else 'not_loaded'),'package_path':(list(getattr(m,'__path__',()) or ()) if isinstance(m,types.ModuleType) else []),'symbol_count':(len(getattr(m,'__dict__',{})) if isinstance(m,types.ModuleType) else 0),'symbols_truncated':(len(getattr(m,'__dict__',{}))>1200 if isinstance(m,types.ModuleType) else False),"
    "'doc':((getattr(m,'__doc__',None) or '') if isinstance(m,types.ModuleType) else ''),"
    "'symbols':[{'name':k,'kind':type(v).__name__,'callable':callable(v),"
    "'doc':((getattr(v,'__doc__',None) or '') if callable(v) else ''),"
    "'bases':([getattr(b,'__name__','?') for b in getattr(v,'__bases__',())] if isinstance(v,_wot_classes) else []),"
    "'mro':([getattr(c,'__name__','?') for c in getattr(v,'__mro__',())] if isinstance(v,_wot_classes) else []),"
    "'members':(sorted([x for x in getattr(v,'__dict__',{}).keys() if isinstance(x,(str,unicode))]) if isinstance(v,_wot_classes) else []),"
    "'member_details':[{'name':mk,'kind':type(mv).__name__,'callable':callable(mv),"
    "'doc':((getattr(mv,'__doc__',None) or '') if callable(mv) else ''),"
    "'is_property':isinstance(mv,property),"
    "'getter':(bool(getattr(mv,'fget',None)) if isinstance(mv,property) else False),"
    "'setter':(bool(getattr(mv,'fset',None)) if isinstance(mv,property) else False),"
    "'getter_type':(type(getattr(mv,'fget',None)).__name__ if isinstance(mv,property) and getattr(mv,'fget',None) is not None else None),"
    "'setter_type':(type(getattr(mv,'fset',None)).__name__ if isinstance(mv,property) and getattr(mv,'fset',None) is not None else None),"
    "'getter_doc':((getattr(getattr(mv,'fget',None),'__doc__',None) or '') if isinstance(mv,property) else ''),"
    "'setter_doc':((getattr(getattr(mv,'fset',None),'__doc__',None) or '') if isinstance(mv,property) else ''),"
    "'filename':(getattr(getattr(mv,'func_code',None),'co_filename',None) if isinstance(mv,types.FunctionType) else None),"
    "'firstlineno':(getattr(getattr(mv,'func_code',None),'co_firstlineno',None) if isinstance(mv,types.FunctionType) else None),'code_names':(list(getattr(getattr(mv,'func_code',None),'co_names',())) if isinstance(mv,types.FunctionType) else []),'code_flags':(getattr(getattr(mv,'func_code',None),'co_flags',None) if isinstance(mv,types.FunctionType) else None),'bytecode_length':(len(getattr(getattr(mv,'func_code',None),'co_code','')) if isinstance(mv,types.FunctionType) else None)} "
    "for mk in (sorted([x for x in getattr(v,'__dict__',{}).keys() if isinstance(x,(str,unicode))]) if isinstance(v,_wot_classes) else []) "
    "for mv in [getattr(v,'__dict__',{}).get(mk)]],"
    "'filename':(getattr(getattr(v,'func_code',None),'co_filename',None) if isinstance(v,types.FunctionType) else None),"
    "'firstlineno':(getattr(getattr(v,'func_code',None),'co_firstlineno',None) if isinstance(v,types.FunctionType) else None),"
    "'argcount':(getattr(getattr(v,'func_code',None),'co_argcount',None) if isinstance(v,types.FunctionType) else None),"
    "'args':(list(getattr(getattr(v,'func_code',None),'co_varnames',())[:getattr(getattr(v,'func_code',None),'co_argcount',0)]) if isinstance(v,types.FunctionType) else []),'code_names':(list(getattr(getattr(v,'func_code',None),'co_names',())) if isinstance(v,types.FunctionType) else []),'code_flags':(getattr(getattr(v,'func_code',None),'co_flags',None) if isinstance(v,types.FunctionType) else None),'bytecode_length':(len(getattr(getattr(v,'func_code',None),'co_code','')) if isinstance(v,types.FunctionType) else None)} "
    "for k in sorted([x for x in m.__dict__.keys() if isinstance(x,(str,unicode))])[:1200] "
    "for v in [m.__dict__.get(k)]] if isinstance(m,types.ModuleType) else []} "
    "for n,m in _wot_modules]; "
    "print('WOT_NATIVE_JSON:'+json.dumps(_wot_rows,ensure_ascii=True))"
)

SCAN_TEMPLATES = {
 "lvl1_executable": "import sys, os, platform; print(repr({'executable':sys.executable,'version':sys.version,'platform':platform.platform(),'prefix':sys.prefix,'argv0':(sys.argv[0] if sys.argv else '')}))",
 "lvl2_native_engine": _NATIVE_ENGINE_PROBE,
 "lvl3_python_runtime": "import sys, types; _wot_loaded=sorted([n for n in sys.modules.keys() if isinstance(n,(str,unicode))]); _wot_builtin=sorted([n for n in getattr(sys,'builtin_module_names',()) if isinstance(n,(str,unicode))]); _wot_meta=[type(x).__name__ for x in getattr(sys,'meta_path',())]; _wot_hooks=[type(x).__name__ for x in getattr(sys,'path_hooks',())]; _wot_flags=getattr(sys,'flags',None); print(repr({'runtime_layer':'embedded-python','implementation':getattr(getattr(sys,'implementation',None),'name',None),'version':sys.version,'version_info':tuple(sys.version_info),'hexversion':getattr(sys,'hexversion',None),'byteorder':sys.byteorder,'maxint':getattr(sys,'maxint',None),'prefix':sys.prefix,'exec_prefix':sys.exec_prefix,'platform':getattr(sys,'platform',None),'path':list(sys.path),'builtin_names':_wot_builtin,'loaded_module_names':_wot_loaded,'loaded_module_count':len(_wot_loaded),'meta_path_types':_wot_meta,'path_hook_types':_wot_hooks,'importer_cache_entries':len(getattr(sys,'path_importer_cache',{})),'flags':repr(_wot_flags),'runtime_probe_scope':'metadata only; no imports, hooks or module execution'}))",
 "lvl4_python_client": "import sys, pkgutil, itertools; _wot_builtin=sorted([n for n in sys.builtin_module_names if isinstance(n,(str,unicode))]); _wot_loaded=sorted([n for n in sys.modules.keys() if isinstance(n,(str,unicode))]); _wot_packages=list(itertools.islice((m for m in sys.modules.values() if hasattr(m,'__path__')),512)); _wot_package_paths=[p for m in _wot_packages for p in list(getattr(m,'__path__',[]) or [])[:4]]; _wot_paths=(list(sys.path)[:128]+_wot_package_paths)[:128]; _wot_unique_paths=sorted(set([p for p in _wot_paths if isinstance(p,(str,unicode)) and p]))[:128]; _wot_rows=[(name,bool(ispkg),type(loader).__name__,str(path)) for path in _wot_unique_paths for loader,name,ispkg in itertools.islice(pkgutil.iter_modules([path]),200) if isinstance(name,(str,unicode))]; _wot_rows=_wot_rows[:5000]; _wot_discovered_names=sorted(set([n for n in sys.builtin_module_names if isinstance(n,str)]+[r[0] for r in _wot_rows])); print(repr({'builtin_module_count':len(_wot_builtin),'builtin_module_names':_wot_builtin,'loaded_module_count':len(_wot_loaded),'loaded_module_names':_wot_loaded,'discovered_module_names':_wot_discovered_names,'discovered_module_count':len(_wot_discovered_names),'module_candidates':_wot_rows,'discovery_limits':{'max_packages':512,'max_package_paths_per_package':4,'max_paths':128,'max_entries_per_path':200,'max_candidate_rows':5000},'discovery_scope':'bounded sys.path and bounded __path__ of loaded packages; no imports','meta_path':[type(x).__name__ for x in getattr(sys,'meta_path',())]}))",
 "lvl5_data_resources": "import sys, types; _wot_keys=('resmgr','resource','vfs','archive','datasection','datasect'); _wot_resource_names=sorted([n for n in sys.modules.keys() if isinstance(n,(str,unicode)) and any(x in n.lower() for x in _wot_keys)])[:32]; _wot_modules=[(n,sys.modules.get(n)) for n in _wot_resource_names]; _wot_rows=[{'module':n,'loaded':isinstance(m,types.ModuleType),'file':getattr(m,'__file__',None) if isinstance(m,types.ModuleType) else None,'symbols':[{'name':k,'kind':type(v).__name__,'callable':callable(v),'doc':str(getattr(v,'__doc__',None) or '')[:1000],'bases':[getattr(b,'__name__','?') for b in getattr(v,'__bases__',())] if isinstance(v,type) else [],'members':sorted([x for x in getattr(v,'__dict__',{}).keys() if isinstance(x,(str,unicode))])[:100] if isinstance(v,type) else []} for k,v in sorted(getattr(m,'__dict__',{}).items())[:300] if isinstance(k,(str,unicode))] if isinstance(m,types.ModuleType) else []} for n,m in _wot_modules]; _wot_res=sys.modules.get('ResMgr'); print(repr({'vfs_probe':'loaded_resource_api_inventory','resource_module_count':len(_wot_rows),'resource_modules':_wot_rows,'resmgr_loaded':isinstance(_wot_res,types.ModuleType),'resmgr_module_present':'ResMgr' in sys.modules,'candidate_scope':'already-loaded modules whose names contain resmgr/resource/vfs/archive/datasection','limits':{'max_modules':32,'max_symbols_per_module':300,'max_class_members':100,'max_doc_chars':1000},'imports_performed':False,'callables_invoked':False,'descriptors_invoked':False,'resource_reads':False,'vfs_traversal':False,'note':'Passive module-dictionary metadata only. This does not enumerate resource paths or prove VFS contents.'}))"
}

def get_scan_template(level_id):
    if level_id not in SCAN_TEMPLATES: raise ValueError("Unknown scan level: " + str(level_id))
    return SCAN_TEMPLATES[level_id]

def validate_template(level_id, source):
    if source != get_scan_template(level_id): raise ValueError("Source differs from reviewed template")
    return True

def evidence_id(level_id, source, response):
    return hashlib.sha256("\0".join((level_id, source, response)).encode("utf-8", "replace")).hexdigest()
