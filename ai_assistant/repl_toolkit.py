"""Python 2.7-compatible, REPL-only introspection toolkit.

The reference/scripts tree is a capability/design reference only. All research
facts must come from the live WoT REPL. Builders below are fixed templates;
user-controlled names and paths are inserted only as quoted data.

Safety model:
* passive namespace/code metadata is the default;
* no arbitrary callable, constructor, property getter or event is invoked;
* dynamic getattr/dir and resource APIs are explicitly marked as potentially
  executing client code and are not part of automatic scans;
* error-based signatures are captured from naturally occurring failures. The
  toolkit never manufactures calls with missing arguments.
"""
from __future__ import absolute_import

import json
import re

try:
    basestring
except NameError:
    basestring = str

_IDENTIFIER = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
_MODULE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*(\.[A-Za-z_][A-Za-z0-9_]*)*$")
MAX_NAME = 240


def _check(value, pattern, label):
    if not isinstance(value, basestring) or not value or len(value) > MAX_NAME or not pattern.match(value):
        raise ValueError("Invalid %s" % label)
    return value


def _q(value):
    return json.dumps(value, ensure_ascii=True)


# Capability catalogue. A capability is a plan for a REPL observation, not
# proof that the corresponding API exists in this particular client runtime.
CAPABILITIES = [
    {"id": "runtime.inventory", "level": 1, "risk": "passive",
     "description": "sys.modules, sys.builtin_module_names, sys.meta_path, sys.path, sys.prefix, sys.version, sys.platform"},
    {"id": "runtime.importers", "level": 1, "risk": "passive",
     "description": "sys.path_hooks, sys.path_importer_cache, importer/finder/loader types and module specs where available"},
    {"id": "namespace.module_dict", "level": 2, "risk": "passive",
     "description": "module __dict__, __name__, __file__, __package__, __path__, __all__, __doc__"},
    {"id": "namespace.dir", "level": 2, "risk": "dynamic",
     "description": "dir(obj), recorded separately because __dir__ may execute code"},
    {"id": "namespace.mapping", "level": 2, "risk": "passive_if_dict",
     "description": "vars(obj) / obj.__dict__ only when the raw dictionary is already available"},
    {"id": "namespace.attribute_lookup", "level": 2, "risk": "dynamic",
     "description": "getattr(obj, name), guarded and opt-in because __getattribute__, __getattr__ and descriptors may execute"},
    {"id": "object.classification", "level": 3, "risk": "passive",
     "description": "type, isinstance against builtin types, inspect predicates, type module/name"},
    {"id": "object.class_hierarchy", "level": 4, "risk": "passive",
     "description": "__bases__, __mro__, metaclass, class namespace and inherited member origins"},
    {"id": "object.slots_descriptors", "level": 4, "risk": "passive",
     "description": "__slots__, member/getset descriptors, property fget/fset/fdel metadata without invoking getters"},
    {"id": "function.signature", "level": 5, "risk": "passive",
     "description": "inspect.getargspec, func_code/__code__, defaults, kwdefaults when present, annotations when present"},
    {"id": "function.code_object", "level": 5, "risk": "passive",
     "description": "co_argcount, co_varnames, co_names, co_consts types, co_freevars, co_cellvars, co_flags, co_filename, co_firstlineno"},
    {"id": "function.bytecode", "level": 5, "risk": "passive",
     "description": "dis.Bytecode where supported, disassemble/code bytes, opcode names and line tables"},
    {"id": "function.source", "level": 5, "risk": "passive_best_effort",
     "description": "inspect.getsource, getsourcelines, getsourcefile, getfile, linecache; unavailable source is recorded"},
    {"id": "documentation", "level": 5, "risk": "passive_best_effort",
     "description": "__doc__, pydoc.getdoc, pydoc.render_doc, module/class/function documentation"},
    {"id": "object.references", "level": 6, "risk": "manual_high_cost",
     "description": "gc.get_objects, gc.get_referrers, gc.get_referents, sys.getrefcount, weakref metadata; bounded and opt-in"},
    {"id": "object.type_statistics", "level": 6, "risk": "bounded_expensive",
     "description": "type counts and shallow object-size estimates; never recursively walk the entire heap by default"},
    {"id": "filesystem.directories", "level": 2, "risk": "read_only",
     "description": "os.listdir, os.scandir where supported, stat/lstat, walk with depth and entry checkpoints"},
    {"id": "filesystem.modules", "level": 2, "risk": "read_only",
     "description": "module file paths, package paths, sys.path and importer cache; no local filesystem evidence is merged into REPL research"},
    {"id": "resources.resmgr", "level": 3, "risk": "read_only_resource_io_opt_in",
     "description": "ResMgr.openSection(path) for a single explicitly selected resource; inspect DataSection type, available members and child keys without writing or extracting"},
    {"id": "resources.packed", "level": 4, "risk": "api_discovery_first",
     "description": "BigWorld ResMgr/DataSection resource containers and packed sections; ops_pack.packPascalString/unpackPascalString/initOpsFormatDef/OpsPacker/OpsUnpacker; serialization.ComponentBinSerializer.serialize, ComponentBinDeserializer.decode/hasItem, ComponentXmlDeserializer.decode; DictPackers.DictPacker/SimpleDictPacker/MergeDictPacker pack/unpack metadata; zipfile.ZipFile.namelist/infolist/read metadata. APIs are discovered first and invoked only through individually approved read operations."},
    {"id": "serialization.formats", "level": 4, "risk": "passive_api_discovery",
     "description": "json, marshal, pickle, struct, component_bin_serializer/deserializer, component_xml_deserializer, definitions and field schemas"},
    {"id": "events.subscriptions", "level": 6, "risk": "passive_if_container",
     "description": "Event/listener collections, weak method proxies, registered callback identities; never call, add, remove or clear handlers"},
    {"id": "state_machines", "level": 6, "risk": "passive_api_discovery",
     "description": "states, transitions, events, observers, validators and node relationships"},
    {"id": "components.entities", "level": 6, "risk": "passive_api_discovery",
     "description": "component descriptors, entity/component registries, interfaces and composition roots"},
    {"id": "network.protocol", "level": 7, "risk": "passive_api_discovery",
     "description": "network component classes, message/serializer metadata and schema names; no network sends"},
    {"id": "errors.contracts", "level": 7, "risk": "capture_only",
     "description": "TypeError/AttributeError/KeyError/ImportError/NotImplementedError from naturally occurring REPL probes, including expected names and types"},
    {"id": "runtime.state", "level": 7, "risk": "passive_snapshot",
     "description": "already-existing runtime object state and relationships, avoiding getters, mutation and broad heap traversal"},
    {"id": "execution.trace", "level": 8, "risk": "passive_code_metadata",
     "description": "bytecode, call names, constants, exception tables where available, line mapping; no execution tracing hooks installed"},
    {"id": "execution.calls", "level": 8, "risk": "capture_only",
     "description": "call relationships inferred from code metadata and observed traces already produced by the client; no monkey-patching"},
]


def capability_catalog():
    """Return a copy suitable for storing in the research plan."""
    return [dict(item) for item in CAPABILITIES]


def build_runtime_inventory_probe():
    """Snapshot Python runtime and module inventories without importing modules."""
    return (
        "import sys,types,json; "
        "_wot_loaded=sorted([n for n in sys.modules.keys() if isinstance(n,(str,unicode))]); "
        "_wot_builtin=sorted([n for n in getattr(sys,'builtin_module_names',()) if isinstance(n,(str,unicode))]); "
        "_wot_meta=[]; "
        "_wot_meta=[{'type':type(x).__name__,'module':getattr(type(x),'__module__',None),'name':getattr(type(x),'__name__',None)} for x in getattr(sys,'meta_path',())]; "
        "_wot_hooks=[{'type':type(x).__name__,'module':getattr(type(x),'__module__',None),'name':getattr(type(x),'__name__',None)} for x in getattr(sys,'path_hooks',())]; "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'version':list(sys.version_info),'version_text':sys.version,"
        "'platform':sys.platform,'prefix':getattr(sys,'prefix',None),'executable':getattr(sys,'executable',None),"
        "'path':list(sys.path),'loaded_modules':_wot_loaded,'loaded_count':len(_wot_loaded),"
        "'builtin_modules':_wot_builtin,'builtin_count':len(_wot_builtin),"
        "'meta_path':_wot_meta,'path_hooks':_wot_hooks,"
        "'importer_cache_keys':sorted([x for x in getattr(sys,'path_importer_cache',{}).keys() if isinstance(x,(str,unicode))]),"
        "'imports_performed':False},ensure_ascii=True))"
    )


def build_module_namespace_probe(module_name):
    name = _check(module_name, _MODULE, "module name")
    return (
        "import sys,types,json; _wot_name=%s; _wot_obj=sys.modules.get(_wot_name); "
        "_wot_ns=(_wot_obj.__dict__ if isinstance(_wot_obj,types.ModuleType) else None); "
        "_wot_keys=sorted([k for k in (_wot_ns.keys() if isinstance(_wot_ns,dict) else ()) if isinstance(k,(str,unicode))]); "
        "_wot_rows=[{'name':k,'type':type(_wot_ns.get(k)).__name__,'module':getattr(type(_wot_ns.get(k)),'__module__',None),"
        "'callable':callable(_wot_ns.get(k)),'doc':((getattr(_wot_ns.get(k),'__doc__',None) or '')[:1000])} for k in _wot_keys]; "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'module':_wot_name,'loaded':_wot_obj is not None,"
        "'file':(_wot_ns.get('__file__') if isinstance(_wot_ns,dict) else None),"
        "'package':(_wot_ns.get('__package__') if isinstance(_wot_ns,dict) else None),"
        "'path':(list(_wot_ns.get('__path__',()) or ()) if isinstance(_wot_ns,dict) else []),"
        "'all':(list(_wot_ns.get('__all__',()) or ()) if isinstance(_wot_ns,dict) else []),"
        "'doc':((_wot_ns.get('__doc__') or '') if isinstance(_wot_ns,dict) else ''),"
        "'namespace_count':len(_wot_keys),'namespace_names':_wot_keys,'symbols':_wot_rows,"
        "'callables_invoked':False},ensure_ascii=True))"
    ) % _q(name)


def build_object_classification_probe(module_name, object_name):
    module = _check(module_name, _MODULE, "module name")
    obj = _check(object_name, _IDENTIFIER, "object name")
    return (
        "import sys,types,inspect,json; _wot_m=sys.modules.get(%s); "
        "_wot_ns=(_wot_m.__dict__ if isinstance(_wot_m,types.ModuleType) else None); "
        "_wot_found=isinstance(_wot_ns,dict) and %s in _wot_ns; "
        "_wot_o=(_wot_ns.get(%s) if _wot_found else None); _wot_t=(type(_wot_o) if _wot_found else None); "
        "_wot_code=(getattr(_wot_o,'func_code',None) or getattr(_wot_o,'__code__',None)) if _wot_found else None; "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'module':%s,'name':%s,'found':_wot_found,"
        "'type_name':(getattr(_wot_t,'__name__',None) if _wot_t else None),"
        "'type_module':(getattr(_wot_t,'__module__',None) if _wot_t else None),"
        "'is_module':bool(_wot_found and inspect.ismodule(_wot_o)),"
        "'is_class':bool(_wot_found and inspect.isclass(_wot_o)),"
        "'is_function':bool(_wot_found and inspect.isfunction(_wot_o)),"
        "'is_method':bool(_wot_found and inspect.ismethod(_wot_o)),"
        "'is_builtin':bool(_wot_found and inspect.isbuiltin(_wot_o)),"
        "'is_routine':bool(_wot_found and inspect.isroutine(_wot_o)),"
        "'is_generator':bool(_wot_found and inspect.isgeneratorfunction(_wot_o)),"
        "'is_property':bool(_wot_found and isinstance(_wot_o,property)),"
        "'is_data_descriptor':bool(_wot_found and inspect.isdatadescriptor(_wot_o)),"
        "'isclass_oldstyle':bool(_wot_found and getattr(types,'ClassType',None) is not None and isinstance(_wot_o,types.ClassType)),"
        "'doc':((getattr(_wot_o,'__doc__',None) or '')[:5000] if _wot_found else ''),"
        "'callable':bool(_wot_found and callable(_wot_o)),"
        "'code':({'argcount':getattr(_wot_code,'co_argcount',None),'nlocals':getattr(_wot_code,'co_nlocals',None),"
        "'varnames':list(getattr(_wot_code,'co_varnames',())),'names':list(getattr(_wot_code,'co_names',())),"
        "'freevars':list(getattr(_wot_code,'co_freevars',())),'cellvars':list(getattr(_wot_code,'co_cellvars',())),"
        "'const_types':[type(x).__name__ for x in getattr(_wot_code,'co_consts',())],"
        "'filename':getattr(_wot_code,'co_filename',None),'firstlineno':getattr(_wot_code,'co_firstlineno',None),"
        "'flags':getattr(_wot_code,'co_flags',None),'stacksize':getattr(_wot_code,'co_stacksize',None),"
        "'bytecode_length':len(getattr(_wot_code,'co_code',''))} if _wot_code is not None else None),"
        "'callables_invoked':False},ensure_ascii=True))"
    ) % (_q(module), _q(obj), _q(obj), _q(module), _q(obj))


def build_class_structure_probe(module_name, class_name):
    module = _check(module_name, _MODULE, "module name")
    name = _check(class_name, _IDENTIFIER, "class name")
    return (
        "import sys,types,inspect,json; _wot_m=sys.modules.get(%s); "
        "_wot_ns=(_wot_m.__dict__ if isinstance(_wot_m,types.ModuleType) else None); "
        "_wot_c=(_wot_ns.get(%s) if isinstance(_wot_ns,dict) else None); "
        "_wot_isclass=inspect.isclass(_wot_c); _wot_dict=(_wot_c.__dict__ if _wot_isclass else {}); "
        "_wot_members=sorted([k for k in _wot_dict.keys() if isinstance(k,(str,unicode))]); "
        "_wot_rows=[{'name':k,'type':type(_wot_dict.get(k)).__name__,"
        "'callable':callable(_wot_dict.get(k)),'property':isinstance(_wot_dict.get(k),property),"
        "'doc':((getattr(_wot_dict.get(k),'__doc__',None) or '')[:2000]),"
        "'getter':bool(getattr(_wot_dict.get(k),'fget',None)) if isinstance(_wot_dict.get(k),property) else False,"
        "'setter':bool(getattr(_wot_dict.get(k),'fset',None)) if isinstance(_wot_dict.get(k),property) else False} for k in _wot_members]; "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'module':%s,'class':%s,'is_class':_wot_isclass,"
        "'bases':[getattr(x,'__name__','?') for x in getattr(_wot_c,'__bases__',())] if _wot_isclass else [],"
        "'mro':[getattr(x,'__name__','?') for x in getattr(_wot_c,'__mro__',())] if _wot_isclass else [],"
        "'metaclass':type(_wot_c).__name__ if _wot_isclass else None,"
        "'slots':list(_wot_dict.get('__slots__',())) if _wot_isclass and isinstance(_wot_dict.get('__slots__',()),(list,tuple)) else _wot_dict.get('__slots__') if _wot_isclass else None,"
        "'member_count':len(_wot_members),'members':_wot_rows,'getters_invoked':False},ensure_ascii=True))"
    ) % (_q(module), _q(name), _q(module), _q(name))


def build_function_detail_probe(module_name, function_name):
    module = _check(module_name, _MODULE, "module name")
    name = _check(function_name, _IDENTIFIER, "function name")
    return (
        "import sys,types,inspect,json; _wot_m=sys.modules.get(%s); "
        "_wot_ns=(_wot_m.__dict__ if isinstance(_wot_m,types.ModuleType) else None); "
        "_wot_f=(_wot_ns.get(%s) if isinstance(_wot_ns,dict) else None); "
        "_wot_code=(getattr(_wot_f,'func_code',None) or getattr(_wot_f,'__code__',None)); "
        "_wot_args=(inspect.getargspec(_wot_f) if inspect.isfunction(_wot_f) or inspect.ismethod(_wot_f) else None); "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'module':%s,'name':%s,'type':type(_wot_f).__name__,"
        "'is_function':inspect.isfunction(_wot_f),'is_method':inspect.ismethod(_wot_f),"
        "'argspec':repr(_wot_args) if _wot_args is not None else None,"
        "'defaults':repr(getattr(_wot_f,'func_defaults',None))[:4000],"
        "'kwdefaults':repr(getattr(_wot_f,'__kwdefaults__',None))[:2000],"
        "'annotations':repr(getattr(_wot_f,'__annotations__',None))[:4000],"
        "'doc':(getattr(_wot_f,'__doc__',None) or '')[:8000],"
        "'globals_names':sorted([k for k in getattr(_wot_f,'func_globals',{}).keys() if isinstance(k,(str,unicode))])[:2000],"
        "'closure_count':len(getattr(_wot_f,'func_closure',()) or ()),"
        "'code':({'argcount':_wot_code.co_argcount,'varnames':list(_wot_code.co_varnames),"
        "'names':list(_wot_code.co_names),'const_types':[type(x).__name__ for x in _wot_code.co_consts],"
        "'const_repr':[repr(x)[:500] for x in _wot_code.co_consts[:200]],"
        "'freevars':list(_wot_code.co_freevars),'cellvars':list(_wot_code.co_cellvars),"
        "'flags':_wot_code.co_flags,'filename':_wot_code.co_filename,"
        "'firstlineno':_wot_code.co_firstlineno,'bytecode_length':len(_wot_code.co_code)} if _wot_code is not None else None),"
        "'target_called':False},ensure_ascii=True))"
    ) % (_q(module), _q(name), _q(module), _q(name))


def build_documentation_probe(module_name, object_name=None):
    module = _check(module_name, _MODULE, "module name")
    if object_name is not None:
        object_name = _check(object_name, _IDENTIFIER, "object name")
    target = "_wot_ns.get(%s)" % _q(object_name) if object_name else "_wot_m"
    return (
        "import sys,types,inspect,pydoc,json; _wot_m=sys.modules.get(%s); "
        "_wot_ns=(_wot_m.__dict__ if isinstance(_wot_m,types.ModuleType) else None); "
        "_wot_o=(%s if isinstance(_wot_ns,dict) else None); "
        "_wot_source=(inspect.getsource(_wot_o)[:20000] if _wot_o is not None else None); "
        "_wot_lines=(inspect.getsourcelines(_wot_o)[1] if _wot_o is not None else None); "
        "_wot_file=(inspect.getsourcefile(_wot_o) or inspect.getfile(_wot_o) if _wot_o is not None else None); "
        "_wot_doc=(pydoc.getdoc(_wot_o)[:12000] if _wot_o is not None else ''); "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'module':%s,'name':%s,'doc':_wot_doc,"
        "'source':_wot_source,'source_first_line':_wot_lines,'file':_wot_file,"
        "'target_called':False},ensure_ascii=True))"
    ) % (_q(module), target, _q(module), _q(object_name))


def build_directory_listing_probe(path):
    if not isinstance(path, basestring) or not path or len(path) > 512:
        raise ValueError("Invalid directory path")
    return (
        "import os,json; _wot_p=%s; _wot_names=sorted(os.listdir(_wot_p)); "
        "_wot_rows=[{'name':n,'is_dir':os.path.isdir(os.path.join(_wot_p,n)),"
        "'is_file':os.path.isfile(os.path.join(_wot_p,n))} for n in _wot_names]; "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'path':_wot_p,'count':len(_wot_rows),'entries':_wot_rows,'error':None},ensure_ascii=True))"
    ) % _q(path)


def build_disassembly_probe(module_name, function_name):
    module = _check(module_name, _MODULE, "module name")
    name = _check(function_name, _IDENTIFIER, "function name")
    return (
        "import sys,types,dis,json; _wot_m=sys.modules.get(%s); "
        "_wot_ns=(_wot_m.__dict__ if isinstance(_wot_m,types.ModuleType) else {}); "
        "_wot_f=_wot_ns.get(%s); _wot_c=(getattr(_wot_f,'func_code',None) or getattr(_wot_f,'__code__',None)); "
        "_wot_s=__import__('StringIO').StringIO(); dis.dis(_wot_c,file=_wot_s); _wot_out=_wot_s.getvalue()[:24000]; "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'module':%s,'name':%s,'disassembly':_wot_out,'function_called':False},ensure_ascii=True))"
    ) % (_q(module), _q(name), _q(module), _q(name))


def build_error_capture_probe():
    """Read the most recent interpreter exception only if sys.exc_info exposes one."""
    return (
        "import sys,traceback,json; _wot_t,_wot_v,_wot_tb=sys.exc_info(); "
        "_wot_text=''.join(traceback.format_exception(_wot_t,_wot_v,_wot_tb))[-12000:] if _wot_t else ''; "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'active_exception':(_wot_t.__name__ if _wot_t else None),"
        "'message':(str(_wot_v)[:4000] if _wot_v is not None else ''),"
        "'traceback':_wot_text,'expected_names':[],"
        "'note':'Capture only; no deliberately incomplete call was executed.'},ensure_ascii=True))"
    )


def build_resource_api_probe():
    """Inspect already-loaded resource/packing modules; do not call their APIs."""
    return (
        "import sys,types,json; _wot_targets=('ResMgr','BigWorld','BWUtil','ops_pack',"
        "'serialization.component_bin_serializer','serialization.component_bin_deserializer',"
        "'serialization.component_xml_deserializer','serialization.definitions','serialization.field',"
        "'common.serialization.component_bin_serializer','common.serialization.component_bin_deserializer',"
        "'common.serialization.component_xml_deserializer','DictPackers','dog_tags_common.components_packer',"
        "'zipfile','gzip','zlib','bz2','tarfile','marshal','pickle','struct'); "
        "_wot_rows=[{'module':_wot_n,'loaded':sys.modules.get(_wot_n) is not None,"
        "'names':sorted([k for k in (sys.modules.get(_wot_n).__dict__ if isinstance(sys.modules.get(_wot_n),types.ModuleType) else {}).keys() if isinstance(k,(str,unicode))])[:4000],"
        "'doc':((sys.modules.get(_wot_n).__dict__.get('__doc__') or '')[:2000] if isinstance(sys.modules.get(_wot_n),types.ModuleType) else '')} for _wot_n in _wot_targets]; "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'resource_modules':_wot_rows,'resource_calls_performed':False},ensure_ascii=True))"
    )


def build_gc_type_summary_probe():
    """Bounded type statistics; avoids referrer traversal and recursive sizing."""
    return (
        "import gc,types,json,collections; _wot_objs=gc.get_objects(); "
        "_wot_counts=collections.Counter([getattr(type(_wot_o),'__module__','?')+'.'+getattr(type(_wot_o),'__name__','?') for _wot_o in _wot_objs]); "
        "_wot_top=sorted(_wot_counts.items(),key=lambda x:(-x[1],x[0]))[:300]; "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'gc_object_count':len(_wot_objs),'type_counts':_wot_top,"
        "'full_heap_walk':True,'referrers_walked':False},ensure_ascii=True))"
    )


def build_dir_probe(module_name, object_name):
    """Opt-in dir(obj); may invoke a custom __dir__ implementation."""
    module = _check(module_name, _MODULE, "module name")
    name = _check(object_name, _IDENTIFIER, "object name")
    return (
        "import sys,types,json; _wot_m=sys.modules.get(%s); "
        "_wot_ns=(_wot_m.__dict__ if isinstance(_wot_m,types.ModuleType) else {}); "
        "_wot_o=_wot_ns.get(%s); _wot_names=sorted([x for x in dir(_wot_o) if isinstance(x,(str,unicode))]); "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'module':%s,'name':%s,'dir_names':_wot_names,"
        "'count':len(_wot_names),'dynamic_dir_may_have_run':True},ensure_ascii=True))"
    ) % (_q(module), _q(name), _q(module), _q(name))


def build_getattr_probe(module_name, object_name, attribute_name):
    """Opt-in getattr(obj, name); may execute __getattribute__/descriptor code."""
    module = _check(module_name, _MODULE, "module name")
    name = _check(object_name, _IDENTIFIER, "object name")
    attribute = _check(attribute_name, _IDENTIFIER, "attribute name")
    return (
        "import sys,types,json; _wot_m=sys.modules.get(%s); "
        "_wot_ns=(_wot_m.__dict__ if isinstance(_wot_m,types.ModuleType) else {}); "
        "_wot_o=_wot_ns.get(%s); _wot_s=object(); _wot_v=getattr(_wot_o,%s,_wot_s); "
        "_wot_found=(_wot_v is not _wot_s); "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'module':%s,'name':%s,'attribute':%s,"
        "'found':_wot_found,'value_type':(type(_wot_v).__name__ if _wot_found else None),"
        "'value_repr':(repr(_wot_v)[:2000] if _wot_found else None),"
        "'dynamic_attribute_access_may_have_run':True},ensure_ascii=True))"
    ) % (_q(module), _q(name), _q(attribute), _q(attribute), _q(module), _q(name), _q(attribute))


def build_directory_page_probe(path, offset=0, page_size=200):
    """Read one page from a directory; callers checkpoint offset between pages."""
    if not isinstance(path, basestring) or not path or len(path) > 512:
        raise ValueError("Invalid directory path")
    offset = int(offset)
    page_size = int(page_size)
    if offset < 0 or page_size < 1 or page_size > 1000:
        raise ValueError("Invalid directory page")
    return (
        "import os,json; _wot_p=%s; _wot_all=sorted(os.listdir(_wot_p)); "
        "_wot_page=_wot_all[%d:%d]; "
        "_wot_rows=[{'name':n,'is_dir':os.path.isdir(os.path.join(_wot_p,n)),"
        "'is_file':os.path.isfile(os.path.join(_wot_p,n))} for n in _wot_page]; "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'path':_wot_p,'offset':%d,"
        "'page_size':%d,'total':len(_wot_all),'next_offset':(%d if %d<len(_wot_all) else None),"
        "'entries':_wot_rows},ensure_ascii=True))"
    ) % (_q(path), offset, offset + page_size, offset, page_size,
         offset + page_size, offset + page_size)


def build_instance_dict_probe(module_name, object_name):
    """Read an already-existing object's raw __dict__; never call its methods."""
    module = _check(module_name, _MODULE, "module name")
    name = _check(object_name, _IDENTIFIER, "object name")
    return (
        "import sys,types,json; _wot_m=sys.modules.get(%s); "
        "_wot_ns=(_wot_m.__dict__ if isinstance(_wot_m,types.ModuleType) else {}); "
        "_wot_o=_wot_ns.get(%s); _wot_d=getattr(_wot_o,'__dict__',None); "
        "_wot_ok=isinstance(_wot_d,dict); "
        "_wot_keys=sorted([k for k in (_wot_d.keys() if _wot_ok else ()) if isinstance(k,(str,unicode))]); "
        "_wot_rows=[{'name':k,'type':type(_wot_d.get(k)).__name__,"
        "'value_repr':repr(_wot_d.get(k))[:1000]} for k in _wot_keys]; "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'module':%s,'name':%s,'dict_available':_wot_ok,"
        "'attribute_count':len(_wot_keys),'attributes':_wot_rows,'methods_called':False},ensure_ascii=True))"
    ) % (_q(module), _q(name), _q(module), _q(name))


def build_resmgr_section_probe(resource_path):
    """Opt-in read of one BigWorld resource section; no writes or recursive walk."""
    if not isinstance(resource_path, basestring) or not resource_path or len(resource_path) > 1024:
        raise ValueError("Invalid resource path")
    return (
        "import ResMgr,types,json; _wot_path=%s; _wot_sec=ResMgr.openSection(_wot_path); "
        "_wot_dir=sorted([x for x in dir(_wot_sec) if isinstance(x,(str,unicode))]) if _wot_sec is not None else []; "
        "_wot_dict=getattr(_wot_sec,'__dict__',None) if _wot_sec is not None else None; "
        "_wot_keys=getattr(_wot_sec,'keys',None) if _wot_sec is not None else None; "
        "_wot_child_names=(_wot_keys() if callable(_wot_keys) else []); "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'resource_path':_wot_path,'found':_wot_sec is not None,"
        "'section_type':(type(_wot_sec).__name__ if _wot_sec is not None else None),"
        "'members':_wot_dir,'dict_names':(sorted([k for k in _wot_dict.keys() if isinstance(k,(str,unicode))]) if isinstance(_wot_dict,dict) else []),"
        "'child_keys':list(_wot_child_names) if isinstance(_wot_child_names,(list,tuple)) else [],"
        "'write_methods_called':False,'recursive_read':False},ensure_ascii=True))"
    ) % _q(resource_path)


# Explicit dispatcher used by ScanCoordinator. Dynamic operations are available
# only by named opt-in IDs; there is no arbitrary source execution interface.
PROBE_BUILDERS = {
    "runtime.inventory": build_runtime_inventory_probe,
    "namespace.module_dict": build_module_namespace_probe,
    "object.instance_dict": build_instance_dict_probe,
    "object.classification": build_object_classification_probe,
    "object.class_hierarchy": build_class_structure_probe,
    "function.signature": build_function_detail_probe,
    "documentation": build_documentation_probe,
    "filesystem.directories": build_directory_listing_probe,
    "function.bytecode": build_disassembly_probe,
    "errors.contracts": build_error_capture_probe,
    "resources.packed": build_resource_api_probe,
    "resources.resmgr_section": build_resmgr_section_probe,
    "namespace.dir": build_dir_probe,
    "namespace.attribute_lookup": build_getattr_probe,
    "filesystem.directory_page": build_directory_page_probe,
}


def build_probe(probe_id, **params):
    """Build one fixed, reviewed probe; reject unknown IDs and bad parameters."""
    builder = PROBE_BUILDERS.get(probe_id)
    if builder is None:
        raise ValueError("Unknown REPL toolkit probe: %s" % probe_id)
    return builder(**params)

