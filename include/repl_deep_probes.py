"""Bounded, read-only deep probes for the live WoT Python 2.7 REPL.

The host runs Python 3.11; returned source is intentionally Python 2.7 syntax.
No probe imports an unloaded game module or invokes target attributes/callables.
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
