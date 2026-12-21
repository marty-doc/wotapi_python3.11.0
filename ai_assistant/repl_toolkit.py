"""Reviewed, read-only REPL introspection command builders.

Generated snippets are Python 2.7-compatible for the embedded WoT runtime.
They inspect only explicitly named, already-loaded objects and never invoke
discovered callables, properties, descriptors, import hooks or constructors.
"""
from __future__ import annotations

import re

_IDENTIFIER = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
_MODULE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*(\.[A-Za-z_][A-Za-z0-9_]*)*$")


def _checked_name(value, pattern, label):
    if not isinstance(value, str) or not pattern.match(value):
        raise ValueError("Invalid %s" % label)
    return value


def _literal(value):
    # Names are validated identifiers/dotted identifiers, so repr is safe.
    return repr(value)


def build_module_namespace_probe(module_name):
    """Read a loaded module's namespace, metadata and symbol types."""
    name = _checked_name(module_name, _MODULE, "module name")
    return (
        "import sys, types, json; "
        "_wot_name=%s; _wot_obj=sys.modules.get(_wot_name); "
        "_wot_dict=(getattr(_wot_obj,'__dict__',None) if isinstance(_wot_obj,types.ModuleType) else None); "
        "_wot_isdict=isinstance(_wot_dict,dict); "
        "_wot_names=sorted([k for k in (_wot_dict.keys() if _wot_isdict else ()) if isinstance(k,(str,unicode))]); "
        "_wot_rows=[{'name':k,'type':type(_wot_dict.get(k)).__name__,'callable':callable(_wot_dict.get(k)),"
        "'module':getattr(_wot_dict.get(k),'__module__',None),"
        "'doc':(getattr(_wot_dict.get(k),'__doc__',None) or '')[:2000]} for k in _wot_names]; "
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'target':_wot_name,'loaded':_wot_obj is not None,"
        "'object_type':(type(_wot_obj).__name__ if _wot_obj is not None else None),"
        "'file':(getattr(_wot_obj,'__file__',None) if _wot_obj is not None else None),"
        "'package':(getattr(_wot_obj,'__package__',None) if _wot_obj is not None else None),"
        "'path':(list(getattr(_wot_obj,'__path__',()) or ()) if _wot_obj is not None else []),"
        "'all':(list(getattr(_wot_obj,'__all__',()) or ()) if _wot_obj is not None else []),"
        "'namespace_count':len(_wot_names),'namespace_names':_wot_names,'symbols':_wot_rows,"
        "'dict_readable':_wot_isdict,'callables_invoked':False,'descriptors_invoked':False},ensure_ascii=True))"
    ) % _literal(name)


def build_object_namespace_probe(module_name, object_name):
    """Resolve one module-dictionary name and inspect its type without calling it."""
    module = _checked_name(module_name, _MODULE, "module name")
    obj = _checked_name(object_name, _IDENTIFIER, "object name")
    return (
        "import sys, types, inspect, json; "
        "_wot_module=sys.modules.get(%s); "
        "_wot_ns=(getattr(_wot_module,'__dict__',None) if isinstance(_wot_module,types.ModuleType) else None); "
        "_wot_present=isinstance(_wot_ns,dict) and %s in _wot_ns; "
        "_wot_obj=(_wot_ns.get(%s) if _wot_present else None); "
        "_wot_type=type(_wot_obj) if _wot_present else None; "
        "_wot_code=(getattr(_wot_obj,'func_code',None) or getattr(_wot_obj,'__code__',None)) if _wot_present else None; "
        "_wot_rows={'module':%s,'name':%s,'present':_wot_present,"
        "'type_name':(_wot_type.__name__ if _wot_type is not None else None),"
        "'type_module':(getattr(_wot_type,'__module__',None) if _wot_type is not None else None),"
        "'is_module':bool(_wot_present and inspect.ismodule(_wot_obj)),"
        "'is_class':bool(_wot_present and inspect.isclass(_wot_obj)),"
        "'is_function':bool(_wot_present and inspect.isfunction(_wot_obj)),"
        "'is_method':bool(_wot_present and inspect.ismethod(_wot_obj)),"
        "'is_builtin':bool(_wot_present and inspect.isbuiltin(_wot_obj)),"
        "'is_routine':bool(_wot_present and inspect.isroutine(_wot_obj)),"
        "'is_data_descriptor':bool(_wot_present and inspect.isdatadescriptor(_wot_obj)),"
        "'doc':((getattr(_wot_obj,'__doc__',None) or '')[:4000] if _wot_present else ''),"
        "'dict_names':(sorted([k for k in _wot_obj.__dict__.keys() if isinstance(k,(str,unicode))]) "
        "if _wot_present and isinstance(getattr(_wot_obj,'__dict__',None),dict) else []),"
        "'bases':([getattr(x,'__name__','?') for x in getattr(_wot_obj,'__bases__',())] "
        "if _wot_present and inspect.isclass(_wot_obj) else []),"
        "'mro':([getattr(x,'__name__','?') for x in getattr(_wot_obj,'__mro__',())] "
        "if _wot_present and inspect.isclass(_wot_obj) else []),"
        "'code':({'argcount':getattr(_wot_code,'co_argcount',None),"
        "'varnames':list(getattr(_wot_code,'co_varnames',())),"
        "'names':list(getattr(_wot_code,'co_names',())),"
        "'constants_count':len(getattr(_wot_code,'co_consts',())),"
        "'constants_types':[type(x).__name__ for x in getattr(_wot_code,'co_consts',())],"
        "'filename':getattr(_wot_code,'co_filename',None),"
        "'firstlineno':getattr(_wot_code,'co_firstlineno',None),"
        "'bytecode_length':len(getattr(_wot_code,'co_code',''))} if _wot_code is not None else None),"
        "'callables_invoked':False,'property_getters_invoked':False}; "
        "print('WOT_TOOLKIT_JSON:'+json.dumps(_wot_rows,ensure_ascii=True))"
    ) % (_literal(module), _literal(obj), _literal(obj), _literal(module), _literal(obj))


def build_directory_listing_probe(path_expression):
    """List one literal directory path; no recursion and no file contents read."""
    if not isinstance(path_expression, str) or not path_expression or len(path_expression) > 512:
        raise ValueError("Invalid directory path")
    # Treat the supplied path as data, never as executable Python.
    return (
        "import os, json; _wot_path=%s; "
        "_wot_rows=[]; "
        "try:\n"
        " _wot_names=sorted(os.listdir(_wot_path)); "
        " _wot_rows=[{'name':n,'is_dir':os.path.isdir(os.path.join(_wot_path,n)),"
        "'is_file':os.path.isfile(os.path.join(_wot_path,n))} for n in _wot_names]; "
        " _wot_error=None\n"
        "except Exception as _wot_exc:\n"
        " _wot_error=type(_wot_exc).__name__+': '+str(_wot_exc)\n"
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'path':_wot_path,'entries':_wot_rows,"
        "'count':len(_wot_rows),'error':_wot_error},ensure_ascii=True))"
    ) % _literal(path_expression)


def build_documentation_probe(module_name, object_name=None):
    """Read exposed documentation only; pydoc/inspect fallbacks are guarded."""
    module = _checked_name(module_name, _MODULE, "module name")
    if object_name is not None:
        object_name = _checked_name(object_name, _IDENTIFIER, "object name")
    target = (
        "_wot_ns.get(%s)" % _literal(object_name)
        if object_name is not None else "_wot_module"
    )
    return (
        "import sys, types, pydoc, inspect, json; "
        "_wot_module=sys.modules.get(%s); "
        "_wot_ns=(getattr(_wot_module,'__dict__',None) if isinstance(_wot_module,types.ModuleType) else None); "
        "_wot_obj=(%s if isinstance(_wot_ns,dict) else None); "
        "_wot_doc=(getattr(_wot_obj,'__doc__',None) or '') if _wot_obj is not None else ''; "
        "_wot_help=''; _wot_sig=None; _wot_file=None; _wot_errors=[]; "
        "try: _wot_help=pydoc.getdoc(_wot_obj)[:12000] if _wot_obj is not None else ''\n"
        "except Exception as _wot_exc: _wot_errors.append('pydoc:'+type(_wot_exc).__name__)\n"
        "try: _wot_file=inspect.getsourcefile(_wot_obj) or inspect.getfile(_wot_obj) if _wot_obj is not None else None\n"
        "except Exception as _wot_exc: _wot_errors.append('file:'+type(_wot_exc).__name__)\n"
        "try:\n"
        " _wot_spec=inspect.getargspec(_wot_obj) if _wot_obj is not None and (inspect.isfunction(_wot_obj) or inspect.ismethod(_wot_obj)) else None\n"
        " _wot_sig=repr(_wot_spec) if _wot_spec is not None else None\n"
        "except Exception as _wot_exc: _wot_errors.append('argspec:'+type(_wot_exc).__name__)\n"
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'module':%s,'name':%s,'doc':_wot_doc[:12000],"
        "'pydoc':_wot_help,'file':_wot_file,'argspec':_wot_sig,'errors':_wot_errors,"
        "'callables_invoked':False},ensure_ascii=True))"
    ) % (_literal(module), target, _literal(module), _literal(object_name))


def build_expected_shape_probe(module_name, object_name):
    """Extract expected argument names without calling the target."""
    module = _checked_name(module_name, _MODULE, "module name")
    obj = _checked_name(object_name, _IDENTIFIER, "object name")
    return (
        "import sys, types, inspect, json; "
        "_wot_m=sys.modules.get(%s); _wot_ns=(getattr(_wot_m,'__dict__',None) if isinstance(_wot_m,types.ModuleType) else None); "
        "_wot_o=(_wot_ns.get(%s) if isinstance(_wot_ns,dict) else None); "
        "_wot_code=(getattr(_wot_o,'func_code',None) or getattr(_wot_o,'__code__',None)) if _wot_o is not None else None; "
        "_wot_spec=None; _wot_error=None; "
        "try:\n"
        " _wot_spec=inspect.getargspec(_wot_o) if _wot_o is not None and (inspect.isfunction(_wot_o) or inspect.ismethod(_wot_o)) else None\n"
        "except Exception as _wot_exc:\n"
        " _wot_error=type(_wot_exc).__name__+': '+str(_wot_exc)\n"
        "print('WOT_TOOLKIT_JSON:'+json.dumps({'module':%s,'name':%s,"
        "'argspec':(repr(_wot_spec) if _wot_spec is not None else None),"
        "'arg_names':(list(getattr(_wot_code,'co_varnames',())[:getattr(_wot_code,'co_argcount',0)]) if _wot_code is not None else []),"
        "'defaults_count':len(getattr(_wot_o,'func_defaults',()) or ()) if _wot_o is not None else None,"
        "'code_names':list(getattr(_wot_code,'co_names',())) if _wot_code is not None else [],"
        "'error':_wot_error,'target_called':False},ensure_ascii=True))"
    ) % (_literal(module), _literal(obj), _literal(module), _literal(obj))
