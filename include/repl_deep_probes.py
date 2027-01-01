"""Bounded, read-only deep probes for the live WoT Python 2.7 REPL.

The host runs Python 3.11; returned source is intentionally Python 2.7 syntax.
Probes avoid broad imports and target callables. The Level 5 module namespace probe imports only its exact requested module when it is absent from sys.modules.
"""
import json
import re


_IDENTIFIER = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
MAX_PATH = 2048


def _name(value):
    if not isinstance(value, str) or not value or len(value) > 512:
        raise ValueError("Invalid qualified name")
    if any(not _IDENTIFIER.match(part) for part in value.split(".")):
        raise ValueError("Invalid qualified name")
    return value


def _resolve_loaded(name):
    """Resolve only through sys.modules and existing namespaces; never import."""
    return (
        "import sys\n"
        "_parts = %s.split('.')\n"
        "_obj = sys.modules.get(_parts[0])\n"
        "if _obj is None: raise LookupError('Top-level module is not loaded')\n"
        "for _part in _parts[1:]:\n"
        "    _ns = getattr(_obj, '__dict__', {})\n"
        "    if _part in _ns:\n"
        "        _obj = _ns[_part]\n"
        "    elif isinstance(_obj, type):\n"
        "        for _base in getattr(_obj, '__mro__', ()):\n"
        "            if _part in getattr(_base, '__dict__', {}):\n"
        "                _obj = _base.__dict__[_part]\n"
        "                break\n"
        "        else: raise LookupError('Inherited member not found: ' + _part)\n"
        "    else: raise LookupError('Member not present in direct namespace: ' + _part)\n"
    ) % json.dumps(name)


def native_module_probe(module_name):
    name = _name(module_name)
    return (
        _resolve_loaded(name) +
        "_ns = getattr(_obj, '__dict__', {})\n"
        "_rows = []\n"
        "for _key in sorted(_ns.keys())[:4000]:\n"
        "    _value = _ns[_key]\n"
        "    _typ = type(_value)\n"
        "    try: _doc = getattr(_value, '__doc__', None)\n"
        "    except Exception: _doc = None\n"
        "    _rows.append({'name': _key, 'type': _typ.__name__, "
        "'type_module': getattr(_typ, '__module__', None), "
        "'callable': callable(_value), 'doc': _doc[:1200] "
        "if isinstance(_doc, basestring) else None})\n"
        "_wot_result['data'] = {'module': %s, "
        "'module_type': type(_obj).__name__, "
        "'file': _ns.get('__file__'), 'doc': (_ns.get('__doc__') or '')[:4000], "
        "'member_count': len(_ns), 'members': _rows, "
        "'truncated': len(_ns) > 4000}\n"
    ) % (json.dumps(name), json.dumps(name))


def descriptor_probe(qualified_name):
    name = _name(qualified_name)
    return (
        _resolve_loaded(name) +
        "_out = {'name': %s, 'type': type(_obj).__name__, 'repr': repr(_obj)[:1000]}\n"
        "for _attr in ('__get__', '__set__', '__delete__', 'fget', 'fset', 'fdel', "
        "'__objclass__', '__name__', '__doc__'):\n"
        "    try:\n"
        "        _v = getattr(_obj, _attr)\n"
        "        _out[_attr] = repr(_v)[:1200]\n"
        "    except Exception as _exc: _out[_attr + '_error'] = repr(_exc)\n"
        "_out['is_data_descriptor'] = (hasattr(type(_obj), '__set__') or "
        "hasattr(type(_obj), '__delete__'))\n"
        "_wot_result['data'] = _out\n"
    ) % json.dumps(name)


def function_detail_probe(qualified_name, include_bytecode=True):
    name = _name(qualified_name)
    return (
        _resolve_loaded(name) +
        "import inspect\n"
        "_out = {'name': %s, 'type': type(_obj).__name__, "
        "'module': getattr(_obj, '__module__', None), "
        "'doc': (getattr(_obj, '__doc__', None) or '')[:4000]}\n"
        "_code = getattr(_obj, 'func_code', getattr(_obj, '__code__', None))\n"
        "if _code is None and inspect.ismethod(_obj):\n"
        "    _fn = getattr(_obj, 'im_func', getattr(_obj, '__func__', None))\n"
        "    _code = getattr(_fn, 'func_code', getattr(_fn, '__code__', None))\n"
        "if _code is not None:\n"
        "    _out['code'] = {'name': _code.co_name, 'filename': _code.co_filename, "
        "'firstlineno': _code.co_firstlineno, 'argcount': _code.co_argcount, "
        "'nlocals': _code.co_nlocals, 'varnames': list(_code.co_varnames), "
        "'names': list(_code.co_names), 'freevars': list(_code.co_freevars), "
        "'cellvars': list(_code.co_cellvars), 'flags': _code.co_flags, "
        "'stacksize': _code.co_stacksize, "
        "'constants': [repr(x)[:500] for x in _code.co_consts[:500]]}\n"
        "    if %s:\n"
        "        try:\n"
        "            import dis, StringIO\n"
        "            _buf = StringIO.StringIO()\n"
        "            dis.dis(_obj, file=_buf)\n"
        "            _out['bytecode'] = _buf.getvalue()[:12000]\n"
        "        except Exception as _exc: _out['bytecode_error'] = repr(_exc)\n"
        "else: _out['code'] = None\n"
        "try:\n"
        "    _args = inspect.getargspec(_obj)\n"
        "    _out['args'] = {'args': list(_args.args), 'varargs': _args.varargs, "
        "'keywords': _args.keywords, 'defaults': repr(_args.defaults)[:2000]}\n"
        "except Exception as _exc: _out['args_error'] = repr(_exc)\n"
        "_wot_result['data'] = _out\n"
    ) % (json.dumps(name), "True" if include_bytecode else "False")


def resource_directory_probe(directory="", offset=0, limit=200):
    path = str(directory or "").replace("\\", "/").strip("/")
    parts = [part for part in path.split("/") if part]
    if len(path) > MAX_PATH or any(part in (".", "..") for part in parts):
        raise ValueError("Unsafe resource directory")
    offset = max(0, int(offset))
    limit = max(1, min(int(limit), 500))
    return (
        "import sys\n"
        "_res = sys.modules.get('ResMgr')\n"
        "if _res is None: raise LookupError('ResMgr is not already loaded')\n"
        "_path = %s\n"
        "_offset = %d\n"
        "_limit = %d\n"
        "_section = _res.root if not _path else _res.openSection(_path)\n"
        "if _section is None: raise IOError('Resource directory not found')\n"
        "_count = len(_section)\n"
        "_rows = []\n"
        "for _idx in range(_offset, min(_count, _offset + _limit)):\n"
        "    try: _name = _section.childName(_idx)\n"
        "    except Exception: _name = None\n"
        "    _full = (_path + '/' if _path else '') + str(_name)\n"
        "    try: _is_dir = bool(_res.isDir(_full))\n"
        "    except Exception: _is_dir = None\n"
        "    try: _is_file = bool(_res.isFile(_full))\n"
        "    except Exception: _is_file = None\n"
        "    _rows.append({'index': _idx, 'name': _name, 'path': _full, "
        "'is_dir': _is_dir, 'is_file': _is_file})\n"
        "_wot_result['data'] = {'directory': _path, 'total_children': _count, "
        "'offset': _offset, 'limit': _limit, 'entries': _rows, "
        "'next_offset': _offset + len(_rows) if _offset + len(_rows) < _count else None}\n"
    ) % (json.dumps(path), offset, limit)


def loaded_module_names_probe():
    """Capture one stable snapshot of loaded module names without importing."""
    return (
        "import sys\n"
        "_wot_result['data'] = sorted(sys.modules.keys())\n"
    )


def loaded_module_page_probe(offset=0, limit=300):
    """Inventory already-loaded modules in bounded pages; never imports modules."""
    offset = max(0, int(offset))
    limit = max(1, min(int(limit), 500))
    return (
        "import sys\n"
        "_all_names = sorted(sys.modules.keys())\n"
        "_names = _all_names[%d:%d]\n"
        "_items = []\n"
        "for _name in _names:\n"
        "    _module = sys.modules.get(_name)\n"
        "    _ns = getattr(_module, '__dict__', {}) if _module is not None else {}\n"
        "    _path = _ns.get('__path__')\n"
        "    _items.append({'name': _name, 'file': _ns.get('__file__'), "
        "'package': _ns.get('__package__'), "
        "'path': list(_path) if _path is not None else None})\n"
        "_next = (%d + len(_names)) if (%d + len(_names)) < len(_all_names) else None\n"
        "_wot_result['data'] = {'items': _items, 'total_modules': len(_all_names), "
        "'offset': %d, 'page_size': %d, 'next_offset': _next, "
        "'truncated': _next is not None}\n"
    ) % (offset, offset + limit, offset, offset, offset, limit)


def import_system_probe(max_cache=500, offset=0):
    """Read importer cache in bounded pages without importing modules."""
    max_cache = max(1, min(int(max_cache), 1000))
    offset = max(0, int(offset))
    return (
        "import sys\n"
        "_hooks = []\n"
        "for _index, _hook in enumerate(list(sys.meta_path)):\n"
        "    _hooks.append({'index': _index, 'type': type(_hook).__name__, "
        "'repr': repr(_hook)[:1000], 'module': getattr(_hook, '__module__', None)})\n"
        "_path_hooks = []\n"
        "for _index, _hook in enumerate(list(sys.path_hooks)):\n"
        "    _path_hooks.append({'index': _index, 'repr': repr(_hook)[:1000], "
        "'module': getattr(_hook, '__module__', None)})\n"
        "_all_keys = sorted(sys.path_importer_cache.keys(), key=lambda x: str(x))\n"
        "_cache = []\n"
        "try:\n"
        "    for _key in _all_keys[%d:%d]:\n"
        "        _finder = sys.path_importer_cache.get(_key)\n"
        "        _cache.append({'path': str(_key), 'finder_type': type(_finder).__name__, "
        "'finder': repr(_finder)[:800]})\n"
        "except Exception as _exc: _cache_error = repr(_exc)\n"
        "_next = (%d + len(_cache)) if (%d + len(_cache)) < len(_all_keys) else None\n"
        "_wot_result['data'] = {'meta_path': _hooks, 'path_hooks': _path_hooks, "
        "'path_importer_cache': _cache, 'cache_size': len(_all_keys), "
        "'cache_offset': %d, 'cache_page_size': %d, 'cache_next_offset': _next, "
        "'cache_truncated': _next is not None, "
        "'cache_error': locals().get('_cache_error')}\n"
    ) % (offset, offset + max_cache, offset, offset, offset, max_cache)


def runtime_health_probe():
    """Read runtime counters and thread metadata; never capture frames or objects."""
    return (
        "import sys, gc, threading\n"
        "_threads = []\n"
        "try:\n"
        "    for _thread in threading.enumerate()[:200]:\n"
        "        _threads.append({'name': getattr(_thread, 'name', None), "
        "'ident': getattr(_thread, 'ident', None), "
        "'daemon': bool(getattr(_thread, 'daemon', False)), "
        "'alive': bool(_thread.is_alive())})\n"
        "except Exception as _exc: _thread_error = repr(_exc)\n"
        "_wot_result['data'] = {'gc_enabled': gc.isenabled(), "
        "'gc_counts': list(gc.get_count()), 'gc_threshold': list(gc.get_threshold()), "
        "'gc_garbage_count': len(gc.garbage), "
        "'thread_count': len(_threads), 'threads': _threads, "
        "'thread_error': locals().get('_thread_error'), "
        "'recursion_limit': sys.getrecursionlimit(), "
        "'default_encoding': getattr(sys, 'getdefaultencoding', lambda: None)()}\n"
    )


def engine_api_probe():
    """Summarize native engine namespaces; full members are read by namespace pages."""
    return (
        "import sys\n"
        "_modules = {}\n"
        "for _name in ('BigWorld', 'ResMgr', 'Math', 'Keys', 'GUI', 'AvatarInputHandler'):\n"
        "    _module = sys.modules.get(_name)\n"
        "    if _module is None:\n"
        "        _modules[_name] = {'loaded': False}\n"
        "        continue\n"
        "    _ns = getattr(_module, '__dict__', {})\n"
        "    _modules[_name] = {'loaded': True, 'file': _ns.get('__file__'), "
        "'member_count': len(_ns), 'namespace_paged': True}\n"
        "_wot_result['data'] = _modules\n"
    )


def resource_api_probe():
    """Summarize ResMgr; complete DataSection members are paged separately."""
    return (
        "import sys\n"
        "_res = sys.modules.get('ResMgr')\n"
        "if _res is None: raise LookupError('ResMgr is not already loaded')\n"
        "_ns = getattr(_res, '__dict__', {})\n"
        "_section = _ns.get('DataSection')\n"
        "_section_ns = getattr(_section, '__dict__', {}) if _section is not None else {}\n"
        "_callable_count = 0\n"
        "for _value in _ns.values():\n"
        "    if callable(_value): _callable_count += 1\n"
        "_wot_result['data'] = {'resmgr_function_count': _callable_count, "
        "'datasection_type': repr(_section)[:500], "
        "'datasection_member_count': len(_section_ns), "
        "'namespace_paged': True}\n"
    )


def engine_type_probe(module_names=None, max_classes=300, max_members=300):
    """Inspect class metadata in selected already-loaded engine modules."""
    names = module_names or (
        "BigWorld", "ResMgr", "Math", "GUI", "AvatarInputHandler",
        "PlayerAvatar", "Account", "Entity", "Vehicle")
    names = [_name(item) for item in names]
    max_classes = max(1, min(int(max_classes), 1000))
    max_members = max(1, min(int(max_members), 1000))
    return (
        "import sys\n"
        "_names = %s\n"
        "_classes = []\n"
        "_missing = []\n"
        "for _module_name in _names:\n"
        "    _module = sys.modules.get(_module_name)\n"
        "    if _module is None:\n"
        "        _missing.append(_module_name)\n"
        "        continue\n"
        "    _ns = getattr(_module, '__dict__', {})\n"
        "    for _key in sorted(_ns.keys()):\n"
        "        _value = _ns[_key]\n"
        "        if not isinstance(_value, type): continue\n"
        "        _bases = []\n"
        "        for _base in getattr(_value, '__bases__', ()):\n"
        "            _bases.append({'name': getattr(_base, '__name__', None), "
        "'module': getattr(_base, '__module__', None)})\n"
        "        _mro = []\n"
        "        for _base in getattr(_value, '__mro__', ())[:50]:\n"
        "            _mro.append({'name': getattr(_base, '__name__', None), "
        "'module': getattr(_base, '__module__', None)})\n"
        "        _class_ns = getattr(_value, '__dict__', {})\n"
        "        _members = sorted(_class_ns.keys())[:%d]\n"
        "        _classes.append({'name': _key, 'module': _module_name, "
        "'bases': _bases, 'mro': _mro, 'metaclass': type(_value).__name__, "
        "'member_count': len(_class_ns), 'members': _members, "
        "'members_truncated': len(_class_ns) > %d})\n"
        "        if len(_classes) >= %d: break\n"
        "    if len(_classes) >= %d: break\n"
        "_wot_result['data'] = {'classes': _classes, 'class_count': len(_classes), "
        "'missing_modules': _missing, 'truncated': len(_classes) >= %d}\n"
    ) % (json.dumps(names), max_members, max_members, max_classes,
         max_classes, max_classes)


def engine_registry_probe(max_modules=300, max_names=None, offset=0):
    """Find all registry-like names in a bounded page of loaded modules."""
    max_modules = max(1, min(int(max_modules), 500))
    if max_names is not None:
        max_names = max(1, int(max_names))
    offset = max(0, int(offset))
    name_loop = (
        "    for _key in sorted(_matching):\n"
        if max_names is None else
        "    for _key in sorted(_matching)[:%d]:\n" % max_names
    )
    return (
        "import sys, re\n"
        "_pattern = re.compile("
        "r'(registry|register|component|manager|callback|event|descriptor|factory|"
        "provider|handler|controller)', re.I)\n"
        "_all_names = sorted(sys.modules.keys())\n"
        "_module_names = _all_names[" + str(offset) + ":" + str(offset + max_modules) + "]\n"
        "_rows = []\n"
        "_name_truncated = False\n"
        "for _module_name in _module_names:\n"
        "    _module = sys.modules.get(_module_name)\n"
        "    _ns = getattr(_module, '__dict__', {}) if _module is not None else {}\n"
        "    _matching = [k for k in _ns.keys() if _pattern.search(str(k))]\n"
        "    _hits = []\n"
        + name_loop +
        "        _value = _ns[_key]\n"
        "        _hits.append({'name': str(_key), 'type': type(_value).__name__, "
        "'callable': callable(_value), "
        "'is_type': isinstance(_value, type)})\n"
        "    if _hits: _rows.append({'module': _module_name, 'matches': _hits})\n"
        "_next = (" + str(offset) + " + len(_module_names)) "
        "if (" + str(offset) + " + len(_module_names)) < len(_all_names) else None\n"
        "_wot_result['data'] = {'modules_scanned': len(_module_names), "
        "'total_modules': len(_all_names), 'offset': " + str(offset) +
        ", 'next_offset': _next, 'modules_with_matches': len(_rows), "
        "'matches': _rows, 'names_truncated': False, "
        "'truncated_modules': _next is not None}\n"
    )


def wot_component_probe(module_names=None, max_modules=40, max_classes=500,
                        max_members=400, max_globals=200, max_values=300):
    """Inspect loaded WoT component classes, descriptors and registries passively."""
    names = module_names or (
        "Avatar", "PlayerAvatar", "components_base.component",
        "components_base.component_controller",
        "components_base.component_descriptor",
        "components_base.auto_properties",
        "script_component.DynamicScriptComponent",
        "script_component.ScriptComponent",
        "battleground.component_loading", "battleground.components",
        "cgf_script.registration",
        "arena_component_system.client_arena_component_system")
    names = [_name(item) for item in names]
    max_modules = max(1, min(int(max_modules), 100))
    max_classes = max(1, min(int(max_classes), 1000))
    max_members = max(1, min(int(max_members), 1000))
    max_globals = max(1, min(int(max_globals), 500))
    max_values = max(1, min(int(max_values), 500))
    return (
        "import sys, types\n"
        "_names = %s[:%d]\n"
        "_max_classes = %d\n"
        "_max_members = %d\n"
        "_max_globals = %d\n"
        "_max_values = %d\n"
        "_modules = []\n"
        "_missing = []\n"
        "_class_total = 0\n"
        "for _module_name in _names:\n"
        "    _module = sys.modules.get(_module_name)\n"
        "    if _module is None:\n"
        "        _missing.append(_module_name)\n"
        "        continue\n"
        "    _ns = getattr(_module, '__dict__', {})\n"
        "    _classes = []\n"
        "    _globals = []\n"
        "    for _key in sorted(_ns.keys()):\n"
        "        _value = _ns[_key]\n"
        "        if isinstance(_value, (type, types.ClassType)):\n"
        "            _class_ns = getattr(_value, '__dict__', {})\n"
        "            _bases = []\n"
        "            for _base in getattr(_value, '__bases__', ())[:50]:\n"
        "                _bases.append({'name': getattr(_base, '__name__', None), "
        "'module': getattr(_base, '__module__', None)})\n"
        "            _mro = []\n"
        "            for _base in getattr(_value, '__mro__', ())[:50]:\n"
        "                _mro.append({'name': getattr(_base, '__name__', None), "
        "'module': getattr(_base, '__module__', None)})\n"
        "            _members = []\n"
        "            for _member_name in sorted(_class_ns.keys())[:_max_members]:\n"
        "                _member = _class_ns[_member_name]\n"
        "                _member_type = type(_member)\n"
        "                _type_ns = getattr(_member_type, '__dict__', {})\n"
        "                _descriptor = {'get': '__get__' in _type_ns, "
        "'set': '__set__' in _type_ns, 'delete': '__delete__' in _type_ns}\n"
        "                _row = {'name': _member_name, "
        "'type': _member_type.__name__, 'callable': callable(_member), "
        "'is_class': isinstance(_member, (type, types.ClassType)), "
        "'descriptor': _descriptor}\n"
        "                _member_ns = getattr(_member, '__dict__', None)\n"
        "                if isinstance(_member_ns, dict):\n"
        "                    _state = {}\n"
        "                    for _state_key in ('fieldName', 'allowedType'):\n"
        "                        if _state_key in _member_ns:\n"
        "                            _state_value = _member_ns[_state_key]\n"
        "                            _simple = (str, unicode, int, long, float, bool)\n"
        "                            _is_simple = isinstance(_state_value, _simple)\n"
        "                            if _is_simple or _state_value is None:\n"
        "                                _state[_state_key] = _state_value\n"
        "                            else:\n"
        "                                _state[_state_key] = {\n"
        "                                    'type': type(_state_value).__name__,\n"
        "                                    'name': getattr(_state_value, '__name__', None),\n"
        "                                    'module': getattr(_state_value, '__module__', None)\n"
        "                                }\n"
        "                    if _state: _row['descriptor_state'] = _state\n"
        "                _members.append(_row)\n"
        "            _classes.append({'name': _key, 'module': _module_name, "
        "'module_file': _ns.get('__file__'), "
        "'class_module': _class_ns.get('__module__'), "
        "'bases': _bases, 'mro': _mro, 'metaclass': type(_value).__name__, "
        "'members': _members, 'member_count': len(_class_ns), "
        "'members_truncated': len(_class_ns) > _max_members})\n"
        "            _class_total += 1\n"
        "            if _class_total >= _max_classes: break\n"
        "        elif len(_globals) < _max_globals and "
        "('component' in str(_key).lower() or 'registry' in str(_key).lower() "
        "or 'register' in str(_key).lower()):\n"
        "            _entry = {'name': str(_key), 'type': type(_value).__name__, "
        "'callable': callable(_value)}\n"
        "            if isinstance(_value, (list, tuple, set, frozenset)):\n"
        "                _items = []\n"
        "                for _item in list(_value)[:_max_values]:\n"
        "                    _items.append({'type': type(_item).__name__, "
        "'name': getattr(_item, '__name__', None), "
        "'module': getattr(_item, '__module__', None), "
        "'is_class': isinstance(_item, (type, types.ClassType))})\n"
        "                _entry['items'] = _items\n"
        "                _entry['item_count'] = len(_value)\n"
        "                _entry['items_truncated'] = len(_value) > _max_values\n"
        "            elif isinstance(_value, dict):\n"
        "                _keys = sorted([str(_item) for _item in _value.keys()])[:_max_values]\n"
        "                _entry['keys'] = _keys\n"
        "                _entry['item_count'] = len(_value)\n"
        "                _entry['items_truncated'] = len(_value) > _max_values\n"
        "            _globals.append(_entry)\n"
        "    _modules.append({'name': _module_name, 'file': _ns.get('__file__'), "
        "'classes': _classes, 'class_count': len(_classes), "
        "'globals': _globals, 'global_count': len(_globals)})\n"
        "    if _class_total >= _max_classes: break\n"
        "_wot_result['data'] = {'modules': _modules, 'missing_modules': _missing, "
        "'requested_modules': len(_names), 'found_modules': len(_modules), "
        "'class_count': _class_total, 'class_limit': _max_classes, "
        "'truncated': _class_total >= _max_classes}\n"
    ) % (json.dumps(names), max_modules, max_classes, max_members,
         max_globals, max_values)


def wot_runtime_links_probe(module_names=None, max_modules=30,
                            max_classes=400, max_members=300,
                            max_globals=300, max_items=100):
    """Inspect loaded event, callback and resource-loading interfaces passively."""
    names = module_names or (
        "BigWorld", "Event", "PlayerEvents", "Avatar",
        "vehicle_systems.stricted_loading",
        "battleground.component_loading",
        "components_base.component_controller",
        "components_base.component_descriptor",
        "script_component.ScriptComponent",
        "script_component.DynamicScriptComponent")
    names = [_name(item) for item in names]
    max_modules = max(1, min(int(max_modules), 100))
    max_classes = max(1, min(int(max_classes), 1000))
    max_members = max(1, min(int(max_members), 1000))
    max_globals = max(1, min(int(max_globals), 500))
    max_items = max(1, min(int(max_items), 300))
    return (
        "import sys, types\n"
        "_names = %s[:%d]\n"
        "_max_classes = %d\n"
        "_max_members = %d\n"
        "_max_globals = %d\n"
        "_max_items = %d\n"
        "_event_pattern = __import__('re').compile("
        "r'(event|callback|handler|subscribe|listener|register|load|resource|component)', "
        "__import__('re').I)\n"
        "_rows = []\n"
        "_missing = []\n"
        "_event_types = ('Event', 'SafeEvent', 'LateEvent', 'Handler', "
        "'ContextEvent', 'EventCallback')\n"
        "_class_total = 0\n"
        "for _module_name in _names:\n"
        "    _module = sys.modules.get(_module_name)\n"
        "    if _module is None:\n"
        "        _missing.append(_module_name)\n"
        "        continue\n"
        "    _ns = getattr(_module, '__dict__', {})\n"
        "    _classes = []\n"
        "    _globals = []\n"
        "    for _key in sorted(_ns.keys()):\n"
        "        _value = _ns[_key]\n"
        "        if isinstance(_value, (type, types.ClassType)):\n"
        "            _class_ns = getattr(_value, '__dict__', {})\n"
        "            _members = []\n"
        "            for _member_name in sorted(_class_ns.keys()):\n"
        "                if _event_pattern.search(str(_member_name)):\n"
        "                    _member = _class_ns[_member_name]\n"
        "                    _code = getattr(_member, 'func_code', None)\n"
        "                    if _code is None:\n"
        "                        _func = getattr(_member, 'im_func', None)\n"
        "                        _code = getattr(_func, 'func_code', None)\n"
        "                    _detail = {'name': str(_member_name), "
        "'type': type(_member).__name__, 'callable': callable(_member)}\n"
        "                    if _code is not None:\n"
        "                        _detail['code'] = {'file': _code.co_filename, "
        "'line': _code.co_firstlineno, 'args': list(_code.co_varnames[:_code.co_argcount])}\n"
        "                    _members.append(_detail)\n"
        "                    if len(_members) >= _max_members: break\n"
        "            _classes.append({'name': str(_key), "
        "'module': getattr(_value, '__module__', None), "
        "'bases': [getattr(_base, '__name__', None) "
        "for _base in getattr(_value, '__bases__', ())[:30]], "
        "'mro': [getattr(_base, '__name__', None) "
        "for _base in getattr(_value, '__mro__', ())[:40]], "
        "'matching_members': _members, "
        "'member_count': len(_class_ns), "
        "'members_truncated': len(_members) >= _max_members})\n"
        "            _class_total += 1\n"
        "            if _class_total >= _max_classes: break\n"
        "        elif (_event_pattern.search(str(_key)) or "
        "_event_pattern.search(type(_value).__name__)) "
        "and len(_globals) < _max_globals:\n"
        "            _entry = {'name': str(_key), 'type': type(_value).__name__, "
        "'module': getattr(type(_value), '__module__', None), "
        "'callable': callable(_value)}\n"
        "            if type(_value).__name__ in _event_types:\n"
        "                _entry['event_object'] = True\n"
        "                if isinstance(_value, (list, tuple)):\n"
        "                    _entry['listener_count'] = len(_value)\n"
        "            if isinstance(_value, (list, tuple, set, frozenset)):\n"
        "                _entry['item_count'] = len(_value)\n"
        "                _entry['items'] = [{'type': type(_item).__name__, "
        "'name': getattr(_item, '__name__', None), "
        "'module': getattr(_item, '__module__', None)} "
        "for _item in list(_value)[:_max_items]]\n"
        "                _entry['items_truncated'] = len(_value) > _max_items\n"
        "            elif isinstance(_value, dict):\n"
        "                _entry['item_count'] = len(_value)\n"
        "                _entry['keys'] = [str(_item) for _item in "
        "list(_value.keys())[:_max_items]]\n"
        "                _entry['items_truncated'] = len(_value) > _max_items\n"
        "            _globals.append(_entry)\n"
        "    _rows.append({'module': _module_name, 'file': _ns.get('__file__'), "
        "'classes': _classes, 'matching_globals': _globals, "
        "'class_count': len(_classes), 'global_count': len(_globals)})\n"
        "    if _class_total >= _max_classes: break\n"
        "_wot_result['data'] = {'modules': _rows, 'missing_modules': _missing, "
        "'requested_modules': len(_names), 'found_modules': len(_rows), "
        "'class_count': _class_total, 'class_limit': _max_classes, "
        "'truncated': _class_total >= _max_classes}\n"
    ) % (json.dumps(names), max_modules, max_classes, max_members,
         max_globals, max_items)


def module_namespace_page_probe(module_name, offset=0, limit=200):
    """Page a module's globals, importing that exact module if needed."""
    name = _name(module_name)
    offset = max(0, int(offset))
    limit = max(1, min(int(limit), 300))
    return (
        "import sys\n"
        "_name = %s\n"
        "_module = sys.modules.get(_name)\n"
        "_import_error = None\n"
        "_import_attempted = _module is None\n"
        "_parent_imports = []\n"
        "_parent_import_errors = []\n"
        "if _import_attempted:\n"
        "    _parts = _name.split('.')\n"
        "    for _index in range(1, len(_parts)):\n"
        "        _parent = '.'.join(_parts[:_index])\n"
        "        if _parent in sys.modules:\n"
        "            _parent_imports.append(_parent)\n"
        "            continue\n"
        "        try:\n"
        "            __import__(_parent, fromlist=['__name__'])\n"
        "            if _parent in sys.modules:\n"
        "                _parent_imports.append(_parent)\n"
        "        except Exception as _parent_exc:\n"
        "            _parent_import_errors.append({'module': _parent, 'error': repr(_parent_exc)})\n"
        "    try:\n"
        "        __import__(_name, fromlist=['__name__'])\n"
        "        _module = sys.modules.get(_name)\n"
        "    except Exception as _exc:\n"
        "        _import_error = repr(_exc)\n"
        "_missing_dependency = None\n"
        "if _import_error and 'No module named ' in _import_error:\n"
        "    _missing_dependency = _import_error.split('No module named ', 1)[1].split(\"'\", 1)[0].split('\"', 1)[0].split(',', 1)[0].strip()\n"
        "_dependency_available = False\n"
        "if _missing_dependency:\n"
        "    _dependency_root = _missing_dependency.split('.', 1)[0]\n"
        "    _dependency_available = (_missing_dependency in sys.modules or _dependency_root in sys.builtin_module_names)\n"
        "_import_failure_kind = None\n"
        "if _missing_dependency:\n"
        "    _import_failure_kind = 'unresolved_import_name'\n"
        "elif _parent_import_errors:\n"
        "    _import_failure_kind = 'parent_package_import_error'\n"
        "elif _import_error:\n"
        "    _import_failure_kind = 'target_module_import_error'\n"
        "_import_resolution_hint = None\n"
        "if _missing_dependency and '.' not in _missing_dependency and len(_parts) > 1:\n"
        "    _import_resolution_hint = 'possible_python2_implicit_relative_import'\n"
        "elif _missing_dependency:\n"
        "    _import_resolution_hint = 'qualified_or_absolute_dependency_missing'\n"
        "_ns = getattr(_module, '__dict__', {}) if _module is not None else {}\n"
        "_keys = sorted([str(_key) for _key in _ns.keys()])\n"
        "_page = _keys[%d:%d]\n"
        "_rows = []\n"
        "for _key in _page:\n"
        "    _value = _ns.get(_key)\n"
        "    _is_class = isinstance(_value, type) or type(_value).__name__ == 'classobj'\n"
        "    _row = {'name': _key, 'type': type(_value).__name__, 'callable': callable(_value), 'is_class': _is_class}\n"
        "    if _is_class:\n"
        "        _row['class_module'] = getattr(_value, '__module__', _name)\n"
        "        _row['class_name'] = getattr(_value, '__name__', _key)\n"
        "        _row['bases'] = [{'name': getattr(_base, '__name__', None), 'module': getattr(_base, '__module__', None)} for _base in getattr(_value, '__bases__', ())]\n"
        "        _row['mro'] = [{'name': getattr(_base, '__name__', None), 'module': getattr(_base, '__module__', None)} for _base in getattr(_value, '__mro__', ())]\n"
        "        _row['member_count'] = len(getattr(_value, '__dict__', {}))\n"
        "    _rows.append(_row)\n"
        "_next = (%d + len(_page)) if (%d + len(_page)) < len(_keys) else None\n"
        "_wot_result['data'] = {'module': _name, 'found': _module is not None, 'import_attempted': _import_attempted, 'import_error': _import_error, 'missing_dependency': _missing_dependency, 'dependency_available': _dependency_available, 'import_failure_kind': _import_failure_kind, 'import_resolution_hint': _import_resolution_hint, 'package_context': '.'.join(_parts[:-1]), 'parent_imports': _parent_imports, 'parent_import_errors': _parent_import_errors, 'total_globals': len(_keys), 'offset': %d, 'page_size': %d, 'members': _rows, 'next_offset': _next, 'truncated': _next is not None}\n"
    ) % (json.dumps(name), offset, offset + limit, offset, offset,
         offset, limit)



def module_import_context_probe(module_names, max_source_chars=12000):
    """Inspect failed-module resources and package directories without importing targets."""
    names = [_name(value) for value in module_names]
    max_source_chars = max(1000, min(int(max_source_chars), 30000))
    return (
        "import sys, os\n"
        "_names = %s\n"
        "_max_chars = %d\n"
        "_res = sys.modules.get('ResMgr')\n"
        "_rows = []\n"
        "for _name in _names:\n"
        "    _parts = _name.split('.')\n"
        "    _parent_name = '.'.join(_parts[:-1])\n"
        "    _parent = sys.modules.get(_parent_name)\n"
        "    _paths = getattr(_parent, '__path__', None) if _parent is not None else None\n"
        "    _row = {'module': _name, 'parent': _parent_name, 'parent_loaded': _parent is not None, 'parent_path': list(_paths) if _paths is not None else None, 'parent_file': getattr(_parent, '__file__', None) if _parent is not None else None, 'parent_loader': type(getattr(_parent, '__loader__', None)).__name__ if _parent is not None else None, 'resmgr_available': _res is not None, 'candidates': [], 'directories': [], 'known_file_checks': [], 'located': False, 'source_read': False, 'source_path': None, 'source_reader': None, 'imports': [], 'error': None}\n"
        "    _search_paths = []\n"
        "    if _paths is not None:\n"
        "        for _path in list(_paths):\n"
        "            if _path not in _search_paths: _search_paths.append(_path)\n"
        "    if not _search_paths:\n"
        "        _row['error'] = 'parent package is not loaded or has no __path__'\n"
        "    else:\n"
        "        _known = []\n"
        "        for _loaded_name, _loaded_module in list(sys.modules.items()):\n"
        "            if _loaded_name == _parent_name or _loaded_name.startswith(_parent_name + '.'):\n"
        "                _loaded_file = getattr(_loaded_module, '__file__', None)\n"
        "                if _loaded_file and _loaded_file not in _known: _known.append(_loaded_file)\n"
        "            if len(_known) >= 5: break\n"
        "        for _known_file in _known:\n"
        "            _check = {'path': str(_known_file)}\n"
        "            if _res is not None:\n"
        "                try: _check['resmgr_is_file'] = bool(_res.isFile(_known_file))\n"
        "                except Exception as _exc: _check['error'] = repr(_exc)\n"
        "            _row['known_file_checks'].append(_check)\n"
        "        for _base in _search_paths:\n"
        "            _base_text = str(_base).replace('\\\\', '/').rstrip('/')\n"
        "            _dir_row = {'path': _base_text, 'is_dir': None, 'keys': [], 'error': None}\n"
        "            if _res is not None:\n"
        "                if hasattr(_res, 'isDir'):\n"
        "                    try: _dir_row['is_dir'] = bool(_res.isDir(_base_text))\n"
        "                    except Exception as _exc: _dir_row['error'] = 'ResMgr.isDir: ' + repr(_exc)\n"
        "                try:\n"
        "                    _dir_section = _res.openSection(_base_text)\n"
        "                    if _dir_section is not None and hasattr(_dir_section, 'keys'):\n"
        "                        _dir_row['keys'] = [str(_key) for _key in _dir_section.keys()][:300]\n"
        "                except Exception as _exc: _dir_row['error'] = (_dir_row['error'] or '') + ' ResMgr.openSection(dir): ' + repr(_exc)\n"
        "            _row['directories'].append(_dir_row)\n"
        "            _module_base = _base_text + '/' + _parts[-1]\n"
        "            _package_dir = {'path': _module_base, 'is_dir': None, 'keys': [], 'error': None}\n"
        "            if _res is not None:\n"
        "                if hasattr(_res, 'isDir'):\n"
        "                    try: _package_dir['is_dir'] = bool(_res.isDir(_module_base))\n"
        "                    except Exception as _exc: _package_dir['error'] = 'ResMgr.isDir: ' + repr(_exc)\n"
        "                try:\n"
        "                    _package_section = _res.openSection(_module_base)\n"
        "                    if _package_section is not None and hasattr(_package_section, 'keys'):\n"
        "                        _package_dir['keys'] = [str(_key) for _key in _package_section.keys()][:300]\n"
        "                except Exception as _exc: _package_dir['error'] = (_package_dir['error'] or '') + ' ResMgr.openSection(package): ' + repr(_exc)\n"
        "            _row['directories'].append(_package_dir)\n"
        "            _file_paths = []\n"
        "            for _root in (_module_base, _module_base.replace('scripts/client/', '', 1) if _module_base.startswith('scripts/client/') else 'scripts/client/' + _module_base):\n"
        "                for _suffix in ('.py', '.pyc', '.pyo'):\n"
        "                    _candidate = _root + _suffix\n"
        "                    if _candidate not in _file_paths: _file_paths.append(_candidate)\n"
        "            for _candidate in _file_paths:\n"
        "                _exists = None\n"
        "                if _res is not None:\n"
        "                    try: _exists = bool(_res.isFile(_candidate))\n"
        "                    except Exception as _exc: _row['candidates'].append({'path': _candidate, 'exists': None, 'error': 'ResMgr.isFile: ' + repr(_exc)})\n"
        "                if _exists is None and os.path.isfile(_candidate): _exists = True\n"
        "                _row['candidates'].append({'path': _candidate, 'exists': _exists})\n"
        "                if not _exists: continue\n"
        "                _row['located'] = True\n"
        "                if _row['source_path'] is None: _row['source_path'] = _candidate\n"
        "                if not _candidate.lower().endswith('.py'): continue\n"
        "                _source = None\n"
        "                if _res is not None:\n"
        "                    try:\n"
        "                        _section = _res.openSection(_candidate)\n"
        "                        if _section is not None and hasattr(_section, 'asString'):\n"
        "                            _source = _section.asString()\n"
        "                            _row['source_reader'] = 'ResMgr.DataSection.asString'\n"
        "                    except Exception as _exc: _row['error'] = 'ResMgr source read: ' + repr(_exc)\n"
        "                if _source is None and os.path.isfile(_candidate):\n"
        "                    try:\n"
        "                        _handle = open(_candidate, 'rb')\n"
        "                        try: _source = _handle.read(_max_chars)\n"
        "                        finally: _handle.close()\n"
        "                        _row['source_reader'] = 'filesystem'\n"
        "                    except Exception as _exc: _row['error'] = 'filesystem source read: ' + repr(_exc)\n"
        "                if _source is not None:\n"
        "                    if not isinstance(_source, basestring): _source = str(_source)\n"
        "                    _row['source_read'] = True\n"
        "                    _matches = []\n"
        "                    for _line_no, _line in enumerate(_source[:_max_chars].splitlines(), 1):\n"
        "                        _stripped = _line.strip()\n"
        "                        if _stripped.startswith('import ') or _stripped.startswith('from '):\n"
        "                            _matches.append({'line': _line_no, 'text': _stripped[:500]})\n"
        "                    _row['imports'] = _matches[:250]\n"
        "                    break\n"
        "            if _row['source_read']: break\n"
        "    _row['source_candidates_checked'] = len(_row['candidates'])\n"
        "    _rows.append(_row)\n"
        "_wot_result['data'] = {'modules': _rows, 'count': len(_rows), 'resmgr_available': _res is not None, 'method': 'ResMgr directory listing + known __file__ calibration + file and package candidates'}\n"
    ) % (json.dumps(names), max_source_chars)

def namespace_page_probe(qualified_name, offset=0, limit=200):
    """Read a page of a loaded module/class namespace without evaluating members."""
    name = _name(qualified_name)
    offset = max(0, int(offset))
    limit = max(1, min(int(limit), 300))
    return (
        "import sys\n"
        "_parts = %s.split('.')\n"
        "_obj = sys.modules.get(_parts[0])\n"
        "_missing = _obj is None\n"
        "if not _missing:\n"
        "    for _part in _parts[1:]:\n"
        "        _ns = getattr(_obj, '__dict__', {})\n"
        "        if _part not in _ns:\n"
        "            _missing = True\n"
        "            break\n"
        "        _obj = _ns[_part]\n"
        "_ns = getattr(_obj, '__dict__', {}) if not _missing else {}\n"
        "_keys = sorted([str(_key) for _key in _ns.keys()])\n"
        "_page = _keys[%d:%d]\n"
        "_rows = []\n"
        "for _key in _page:\n"
        "    _value = _ns.get(_key)\n"
        "    _rows.append({'name': _key, 'type': type(_value).__name__, "
        "'callable': callable(_value), "
        "'is_class': isinstance(_value, type) or type(_value).__name__ == 'classobj', "
        "'module': getattr(type(_value), '__module__', None)})\n"
        "_next = (%d + len(_page)) if (%d + len(_page)) < len(_keys) else None\n"
        "_wot_result['data'] = {'target': %s, 'found': not _missing, "
        "'total_members': len(_keys), 'offset': %d, 'page_size': %d, "
        "'members': _rows, 'next_offset': _next, 'truncated': _next is not None}\n"
    ) % (json.dumps(name), offset, offset + limit, offset, offset,
         json.dumps(name), offset, limit)


def _loaded_pattern_page_probe(pattern, module_names, offset=0, limit=5):
    """Search a stable loaded-module snapshot; return one bounded module page."""
    names = [str(item) for item in (module_names or [])]
    offset = max(0, int(offset))
    limit = max(1, min(int(limit), 20))
    return (
        "import sys, re, types\n"
        "_pattern = re.compile(%s, re.I)\n"
        "_all_names = %s\n"
        "_names = _all_names[%d:%d]\n"
        "_rows = []\n"
        "_matched_modules = 0\n"
        "_matched_classes = 0\n"
        "for _module_name in _names:\n"
        "    _module = sys.modules.get(_module_name)\n"
        "    _ns = getattr(_module, '__dict__', {}) if _module is not None else {}\n"
        "    _globals = []\n"
        "    _classes = []\n"
        "    for _key in sorted(_ns.keys(), key=lambda _x: str(_x)):\n"
        "        _value = _ns[_key]\n"
        "        _key_text = str(_key)\n"
        "        _is_class = isinstance(_value, type) or type(_value).__name__ == 'classobj'\n"
        "        if _is_class:\n"
        "            _class_ns = getattr(_value, '__dict__', {})\n"
        "            _member_names = [str(_member_name) for _member_name in _class_ns.keys() "
        "if _pattern.search(str(_member_name))]\n"
        "            _class_match = bool(_pattern.search(_key_text) or _member_names)\n"
        "            if _class_match:\n"
        "                _bases = []\n"
        "                for _base in getattr(_value, '__bases__', ()):\n"
        "                    _bases.append({'name': getattr(_base, '__name__', None), "
        "'module': getattr(_base, '__module__', None)})\n"
        "                _mro = []\n"
        "                for _base in getattr(_value, '__mro__', ()):\n"
        "                    _mro.append({'name': getattr(_base, '__name__', None), "
        "'module': getattr(_base, '__module__', None)})\n"
        "                _classes.append({'name': _key_text, "
        "'class_module': getattr(_value, '__module__', None), "
        "'metaclass': type(_value).__name__, 'bases': _bases, 'mro': _mro, "
        "'member_count': len(_class_ns), 'matching_members': sorted(_member_names)})\n"
        "        elif (_pattern.search(_key_text) or "
        "_pattern.search(type(_value).__name__) or "
        "(_pattern.search(_module_name) and type(_value) in "
        "(list, tuple, set, frozenset, dict))):\n"
        "            _entry = {'name': _key_text, 'type': type(_value).__name__, "
        "'callable': callable(_value), 'module': getattr(type(_value), '__module__', None)}\n"
        "            if type(_value) in (list, tuple, set, frozenset, dict):\n"
        "                _entry['item_count'] = len(_value)\n"
        "                _entry['container_type'] = type(_value).__name__\n"
        "            _globals.append(_entry)\n"
        "    if _classes or _globals:\n"
        "        _rows.append({'module': _module_name, 'file': _ns.get('__file__'), "
        "'classes': _classes, 'globals': _globals, "
        "'class_count': len(_classes), 'global_count': len(_globals)})\n"
        "        _matched_modules += 1\n"
        "        _matched_classes += len(_classes)\n"
        "_next = (%d + len(_names)) if (%d + len(_names)) < len(_all_names) else None\n"
        "_wot_result['data'] = {'modules_scanned': len(_names), "
        "'total_modules': len(_all_names), 'offset': %d, 'page_size': %d, "
        "'next_offset': _next, 'modules_with_matches': _matched_modules, "
        "'class_count': _matched_classes, 'modules': _rows, "
        "'truncated': _next is not None}\n"
    ) % (json.dumps(pattern), json.dumps(names), offset, offset + limit,
         offset, offset, offset, limit)


def wot_component_page_probe(module_names, offset=0, limit=5):
    """Page through a stable loaded-module snapshot for component surfaces."""
    return _loaded_pattern_page_probe(
        r'(component|entity|vehicle|descriptor|property|controller|system|cgf|'
        r'scriptcomponent|replicable|registry|factory|network|avatar|replica)',
        module_names, offset, limit)


def wot_runtime_links_page_probe(module_names, offset=0, limit=5):
    """Page through a stable loaded-module snapshot for runtime links."""
    return _loaded_pattern_page_probe(
        r'(event|callback|handler|listener|subscribe|dispatch|register|resource|'
        r'load|manager|provider|controller|factory|replicat|network|message|rpc)',
        module_names, offset, limit)


def wot_combined_page_probe(module_names, offset=0, limit=20):
    """Search component and runtime-link surfaces in one module pass."""
    return _loaded_pattern_page_probe(
        r'(component|entity|vehicle|descriptor|property|controller|system|cgf|'
        r'scriptcomponent|replicable|registry|factory|network|avatar|replica|'
        r'event|callback|handler|listener|subscribe|dispatch|register|resource|'
        r'load|manager|provider|message|rpc)',
        module_names, offset, limit)


def deep_targets_page_probe(targets, limit=200, max_targets=4):
    """Inspect a bounded batch of class/container targets in one passive REPL call."""
    max_targets = max(1, min(int(max_targets), 4))
    targets = list(targets or [])[:max_targets]
    limit = max(1, min(int(limit), 200))
    return (
        "import sys\n"
        "_targets = %s\n"
        "_limit = %d\n"
        "_results = []\n"
        "for _target in _targets:\n"
        "    _kind = _target.get('kind')\n"
        "    _module_name = _target.get('module')\n"
        "    _name = _target.get('name')\n"
        "    _offset = max(0, int(_target.get('offset', 0)))\n"
        "    _rows = []\n"
        "    _found = False\n"
        "    _total = 0\n"
        "    _reason = 'unsupported_target_kind'\n"
        "    _module_loaded = False\n"
        "    _symbol_found = False\n"
        "    _is_class = False\n"
        "    if _kind == 'class':\n"
        "        _module = sys.modules.get(_module_name)\n"
        "        _module_loaded = _module is not None\n"
        "        _ns = getattr(_module, '__dict__', {}) if _module_loaded else {}\n"
        "        _symbol_found = _name in _ns\n"
        "        _obj = _ns.get(_name) if _symbol_found else None\n"
        "        _is_class = (isinstance(_obj, type) or "
        "type(_obj).__name__ == 'classobj') if _symbol_found else False\n"
        "        if not _module_loaded: _reason = 'module_not_loaded'\n"
        "        elif not _symbol_found: _reason = 'symbol_not_found'\n"
        "        elif not _is_class: _reason = 'not_class'\n"
        "        else: _reason = 'found'\n"
        "        if _is_class:\n"
        "            _found = True\n"
        "            _class_type = type(_obj).__name__\n"
        "            _bases = [{'name': getattr(_base, '__name__', None), "
        "'module': getattr(_base, '__module__', None)} "
        "for _base in getattr(_obj, '__bases__', ())]\n"
        "            _mro = [{'name': getattr(_base, '__name__', None), "
        "'module': getattr(_base, '__module__', None)} "
        "for _base in getattr(_obj, '__mro__', ())]\n"
        "            _class_ns = getattr(_obj, '__dict__', {})\n"
        "            _keys = sorted([str(_key) for _key in _class_ns.keys()])\n"
        "            _page = _keys[_offset:_offset + _limit]\n"
        "            for _key in _page:\n"
        "                _member = _class_ns.get(_key)\n"
        "                _member_type = type(_member)\n"
        "                _type_ns = getattr(_member_type, '__dict__', {})\n"
        "                _descriptor = {'get': '__get__' in _type_ns, "
        "'set': '__set__' in _type_ns, 'delete': '__delete__' in _type_ns}\n"
        "                _rows.append({'name': _key, 'type': _member_type.__name__, "
        "'callable': callable(_member), 'descriptor': _descriptor})\n"
        "            _total = len(_keys)\n"
        "    elif _kind == 'global':\n"
        "        _module = sys.modules.get(_module_name)\n"
        "        _ns = getattr(_module, '__dict__', {}) if _module is not None else {}\n"
        "        _found = _name in _ns\n"
        "        _value = _ns.get(_name) if _found else None\n"
        "        if _found and type(_value) in (dict, list, tuple, set, frozenset):\n"
        "            if type(_value) is dict:\n"
        "                _items = sorted(_value.keys(), "
        "key=lambda _x: (type(_x).__name__, id(_x)))\n"
        "                _page = _items[_offset:_offset + _limit]\n"
        "                for _key in _page:\n"
        "                    _simple = isinstance(_key, "
        "(str, unicode, int, long, float, bool))\n"
        "                    _rows.append({'index': _offset + len(_rows), "
        "'key_type': type(_key).__name__, "
        "'key': repr(_key)[:200] if _simple else None, "
        "'value_type': type(_value[_key]).__name__})\n"
        "            else:\n"
        "                _items = list(_value)\n"
        "                if type(_value) in (set, frozenset):\n"
        "                    _items.sort(key=lambda _x: "
        "(type(_x).__name__, id(_x)))\n"
        "                _page = _items[_offset:_offset + _limit]\n"
        "                for _item in _page:\n"
        "                    _rows.append({'index': _offset + len(_rows), "
        "'type': type(_item).__name__, "
        "'name': getattr(type(_item), '__name__', None), "
        "'module': getattr(type(_item), '__module__', None)})\n"
        "            _total = len(_value)\n"
        "    _next = (_offset + len(_rows)) if _found and (_offset + len(_rows)) < _total "
        "else None\n"
        "    _results.append({'kind': _kind, 'module': _module_name, "
        "'name': _name, 'target': _target.get('target'), 'found': _found,\n"
        "        'module_loaded': _module_loaded if _kind == 'class' else None,\n"
        "        'symbol_found': _symbol_found if _kind == 'class' else None,\n"
        "        'is_class': _is_class if _kind == 'class' else None,\n"
        "        'reason': _reason,\n"
        "        'class_type': _class_type if _kind == 'class' and _found else None,\n"
        "        'bases': _bases if _kind == 'class' and _found else [],\n"
        "        'mro': _mro if _kind == 'class' and _found else [],\n"
        "        'container_type': type(_value).__name__ "
        "if _kind == 'global' and _found else None,\n"
        "        'total_items': _total,\n"
        "        'total_members': _total if _kind == 'class' else None,\n"
        "        'offset': _offset, 'page_size': _limit,\n"
        "        'items': _rows if _kind == 'global' else None,\n"
        "        'members': _rows if _kind == 'class' else None,\n"
        "        'next_offset': _next, 'truncated': _next is not None})\n"
        "_wot_result['data'] = {'results': _results, "
        "'target_count': len(_results), 'page_limit': _limit}\n"
    ) % (json.dumps(targets), limit)


def native_interface_candidates_probe():
    """Cross-check native interface stub names against loaded modules only."""
    names = (
        "AnimationSequence", "BattleRoyaleAbilities", "BeamRibbonComponent",
        "CGF", "CgfStateMachine", "Compound", "CompoundLib",
        "CustomizationSlots", "DamageComponents", "DebugDrawer",
        "Destructibles", "DynamicSceneCache", "EdgeDrawer", "Entity",
        "GUI", "GameplayDebug", "GpuDecals", "Hangar", "InstantStatuses",
        "LightComponents", "Math", "NetworkFilters", "OpenAutomateWrapper",
        "Options", "Particle", "Physics", "Pixie", "PrefabEffectsAvailability",
        "ResMgr", "Romp", "ScaleformFileLoader", "Sound", "Statuses", "Steam",
        "UIComponents", "VSE", "VehicleComponents", "WGC", "WebRender",
        "WhiteTigerComponents", "WoT", "_BWp", "_WWISE", "armor_inspector",
        "cgf_modules.game_events", "cgf_modules.sequence_events",
        "cgf_modules.variable_components", "cgf_network",
        "game_loading_bindings", "objects_hierarchy", "vehicle_hierarchy",
        "wg_debug")
    return (
        "import sys\n"
        "_names = %s\n"
        "_rows = []\n"
        "for _name in _names:\n"
        "    _module = sys.modules.get(_name)\n"
        "    _ns = getattr(_module, '__dict__', {}) if _module is not None else {}\n"
        "    _rows.append({'name': _name, 'loaded': _module is not None, "
        "'file': _ns.get('__file__'), 'package': _ns.get('__package__')})\n"
        "_wot_result['data'] = {'source': 'izeberg/wot-src EU _stubs', "
        "'reference_version': '2.4.2.5556', "
        "'reference_url': 'https://github.com/izeberg/wot-src/tree/EU/_stubs', "
        "'verified_by': 'live REPL sys.modules lookup', 'imported': False, "
        "'candidates': _rows, 'candidate_count': len(_rows)}\n"
    ) % (json.dumps(names),)


def class_member_page_probe(qualified_name, offset=0, limit=100):
    """Read class members using the exact loaded module and class name."""
    name = _name(qualified_name)
    module_name, class_name = name.rsplit(".", 1)
    offset = max(0, int(offset))
    limit = max(1, min(int(limit), 200))
    return (
        "import sys\n"
        "_module_name = %s\n"
        "_class_name = %s\n"
        "_module = sys.modules.get(_module_name)\n"
        "if _module is None:\n"
        "    raise LookupError('Class module is not loaded: ' + _module_name)\n"
        "_module_ns = getattr(_module, '__dict__', {})\n"
        "_obj = _module_ns.get(_class_name)\n"
        "if _obj is None:\n"
        "    raise LookupError("
        "'Class is not present in module namespace: ' + _class_name)\n"
        "_is_class = (isinstance(_obj, type) or\n"
        "              type(_obj).__name__ == 'classobj')\n"
        "if not _is_class:\n"
        "    raise LookupError('Target is not a class: ' + _class_name)\n"
        "_ns = getattr(_obj, '__dict__', {})\n"
        "_keys = sorted([str(_key) for _key in _ns.keys()])\n"
        "_page = _keys[%d:%d]\n"
        "_rows = []\n"
        "for _key in _page:\n"
        "    _member = _ns.get(_key)\n"
        "    _member_type = type(_member)\n"
        "    _type_ns = getattr(_member_type, '__dict__', {})\n"
        "    _descriptor = {'get': '__get__' in _type_ns, "
        "'set': '__set__' in _type_ns, 'delete': '__delete__' in _type_ns}\n"
        "    _rows.append({'name': _key, 'type': _member_type.__name__, "
        "'callable': callable(_member), 'is_class': "
        "isinstance(_member, type) or _member_type.__name__ == 'classobj', "
        "'descriptor': _descriptor})\n"
        "_next = (%d + len(_page)) if (%d + len(_page)) < len(_keys) else None\n"
        "_wot_result['data'] = {'target': %s, 'found': True, "
        "'class_type': type(_obj).__name__, 'bases': ["
        "{'name': getattr(_base, '__name__', None), "
        "'module': getattr(_base, '__module__', None)} "
        "for _base in getattr(_obj, '__bases__', ())], "
        "'mro': [{'name': getattr(_base, '__name__', None), "
        "'module': getattr(_base, '__module__', None)} "
        "for _base in getattr(_obj, '__mro__', ())], "
        "'total_members': len(_keys), 'offset': %d, 'page_size': %d, "
        "'members': _rows, 'next_offset': _next,\n"
        "'truncated': _next is not None}\n"
    ) % (json.dumps(module_name), json.dumps(class_name), offset,
         offset + limit, offset, offset, json.dumps(name), offset, limit)


def global_container_page_probe(module_name, global_name, offset=0, limit=100):
    """Page through a loaded module's plain container without calling its values."""
    module_name = _name(module_name)
    global_name = _name(global_name)
    offset = max(0, int(offset))
    limit = max(1, min(int(limit), 200))
    return (
        "import sys\n"
        "_module = sys.modules.get(%s)\n"
        "_ns = getattr(_module, '__dict__', {}) "
        "if _module is not None else {}\n"
        "_found = %s in _ns\n"
        "_value = _ns.get(%s) if _found else None\n"
        "_kind = type(_value).__name__\n"
        "_rows = []\n"
        "if type(_value) is dict:\n"
        "    _keys = sorted(_value.keys(), key=lambda _x: "
        "(type(_x).__name__, id(_x)))\n"
        "    _page = _keys[%s:%s]\n"
        "    for _key in _page:\n"
        "        _simple = isinstance(_key, (str, unicode, int, long, float, bool))\n"
        "        _rows.append({'index': %s + len(_rows), "
        "'key_type': type(_key).__name__, "
        "'key': repr(_key)[:200] if _simple else None, "
        "'value_type': type(_value[_key]).__name__})\n"
        "elif type(_value) in (list, tuple, set, frozenset):\n"
        "    _items = list(_value)\n"
        "    if type(_value) in (set, frozenset):\n"
        "        _items.sort(key=lambda _x: (type(_x).__name__, id(_x)))\n"
        "    _page = _items[%s:%s]\n"
        "    for _item in _page:\n"
        "        _rows.append({'index': %s + len(_rows), "
        "'type': type(_item).__name__, "
        "'name': getattr(type(_item), '__name__', None), "
        "'module': getattr(type(_item), '__module__', None)})\n"
        "else:\n"
        "    _items = []\n"
        "_total = len(_value) if _found and type(_value) in "
        "(dict, list, tuple, set, frozenset) else 0\n"
        "_next = (%s + len(_rows)) if (%s + len(_rows)) < _total else None\n"
        "_wot_result['data'] = {'module': %s, 'name': %s, "
        "'found': _found, 'container_type': _kind, 'total_items': _total, "
        "'offset': %s, 'page_size': %s, 'items': _rows, "
        "'next_offset': _next, 'truncated': _next is not None}\n"
    ) % (json.dumps(module_name), json.dumps(global_name),
         json.dumps(global_name), str(offset), str(offset + limit), str(offset),
         str(offset), str(offset + limit), str(offset), str(offset), str(offset),
         json.dumps(module_name), json.dumps(global_name), str(offset), str(limit))
