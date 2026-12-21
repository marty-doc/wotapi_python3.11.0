"""Comprehensive, serialized WoT REPL research tools.

This module runs in the Python 3.11 host. Every generated probe is deliberately
written in Python 2.7-compatible syntax for the in-game client.
"""
import json
import re
import threading
import uuid


OUTPUT_MARKER = "WOTSCAN_JSON:"
LEVEL_NAMES = (
    "lvl1_architecture", "lvl2_components", "lvl3_packages",
    "lvl4_modules", "lvl5_types", "lvl6_members",
    "lvl7_objects", "lvl8_implementation",
)


class REPLToolsError(RuntimeError):
    pass


class REPLTools:
    """Build, serialize, execute, and decode safe REPL research operations."""

    def __init__(self, transport=None, logger=None, max_output_chars=60000000):
        self.transport = transport
        self.logger = logger
        self.max_output_chars = int(max_output_chars)
        self.lock = threading.RLock()
        self.sequence = 0

    def attach(self, transport):
        with self.lock:
            self.transport = transport

    def execute(self, code):
        if not isinstance(code, str) or not code.strip():
            raise ValueError("REPL source must be a non-empty string")
        if self.transport is None:
            raise REPLToolsError("REPL transport is not configured")
        with self.lock:
            self.sequence += 1
            result = self.transport.execute(code)
            if len(result) > self.max_output_chars:
                raise REPLToolsError("REPL output exceeded host safety limit")
            return result

    @staticmethod
    def validate_name(name):
        if not isinstance(name, str) or not name or len(name) > 512:
            raise ValueError("Invalid Python qualified name")
        parts = name.split(".")
        if any(not re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", p) for p in parts):
            raise ValueError("Only dotted Python identifiers are accepted")
        return name

    @staticmethod
    def _literal(value):
        return json.dumps(value, ensure_ascii=True)

    @staticmethod
    def _probe(body, token=None):
        token = token or uuid.uuid4().hex
        # body is a trusted probe assembled by this module, never user code.
        return (
            "import json, sys, traceback\n"
            "_wot_result = {'token': %r, 'ok': True, 'data': None}\n" % token
            + "try:\n"
            + "".join("    " + line if line.strip() else line
                      for line in body.splitlines(True))
            + "except BaseException as _wot_exc:\n"
            + "    _wot_result = {'token': %r, 'ok': False, "
              "'error': repr(_wot_exc), 'traceback': traceback.format_exc()}\n"
              % token
            + "try:\n"
            + "    print(%r + json.dumps(_wot_result, "
              "ensure_ascii=True, default=lambda x: repr(x)))\n"
              % OUTPUT_MARKER
            + "except BaseException:\n"
            + "    print(%r + repr(_wot_result))\n" % OUTPUT_MARKER
        )

    @staticmethod
    def decode_result(output):
        marker = OUTPUT_MARKER
        positions = [m.start() for m in re.finditer(re.escape(marker), output)]
        if not positions:
            return {"ok": False, "error": "Structured result marker not found",
                    "raw": output}
        payload = output[positions[-1] + len(marker):].strip().splitlines()[0]
        try:
            return json.loads(payload)
        except ValueError:
            return {"ok": False, "error": "Could not decode structured result",
                    "raw": payload}

    def run_probe(self, body, token=None):
        return self.decode_result(self.execute(self._probe(body, token)))

    def capabilities_probe(self):
        body = (
            "import sys, platform, inspect, types\n"
            "data = {'python_version': sys.version, "
            "'python_implementation': platform.python_implementation(), "
            "'platform': sys.platform, 'inspect_signature': "
            "hasattr(inspect, 'signature'), 'getargspec': "
            "hasattr(inspect, 'getargspec'), 'dis': False, "
            "'ast': False, 'pkgutil': False}\n"
            "try:\n import dis\n data['dis'] = True\n"
            "except Exception: pass\n"
            "try:\n import ast\n data['ast'] = True\n"
            "except Exception: pass\n"
            "try:\n import pkgutil\n data['pkgutil'] = True\n"
            "except Exception: pass\n"
            "data['builtins'] = sorted([x for x in dir(__builtins__) "
            "if not x.startswith('_')])[:500]\n"
            "_wot_result['data'] = data\n"
        )
        return self.run_probe(body)

    def loaded_modules_probe(self):
        return self._probe(
            "import sys\n"
            "items = []\n"
            "for name in sorted(sys.modules.keys()):\n"
            "    mod = sys.modules.get(name)\n"
            "    namespace = getattr(mod, '__dict__', {}) if mod is not None else {}\n"
            "    items.append({'name': name, 'file': namespace.get('__file__'), "
            "'package': namespace.get('__package__'), "
            "'path': list(namespace.get('__path__', [])) "
            "if namespace.get('__path__') is not None else None})\n"
            "_wot_result['data'] = items\n"
        )

    def sys_path_probe(self):
        return self._probe(
            "import sys\n"
            "_wot_result['data'] = {'sys_path': list(sys.path), "
            "'meta_path': [repr(x) for x in sys.meta_path], "
            "'path_hooks': [repr(x) for x in sys.path_hooks], "
            "'prefix': sys.prefix, 'executable': getattr(sys, 'executable', None)}\n"
        )

    def module_candidates_probe(self, prefix=None):
        prefix = prefix or ""
        body = (
            "import pkgutil\n"
            "items = []\n"
            "for item in pkgutil.iter_modules():\n"
            "    name = item[1]\n"
            "    if name.startswith(%r):\n"
            "        items.append({'name': name, 'is_package': bool(item[2]), "
            "'finder': repr(item[0])})\n" % prefix
            + "_wot_result['data'] = items\n"
        )
        return self._probe(body)

    def import_probe(self, module_name):
        name = self.validate_name(module_name)
        return self._probe(
            "import importlib\n"
            "name = %r\n"
            "try:\n"
            "    module = importlib.import_module(name)\n"
            "    ns = getattr(module, '__dict__', {})\n"
            "    _wot_result['data'] = {'name': name, 'ok': True, "
            "'file': ns.get('__file__'), 'package': ns.get('__package__'), "
            "'path': list(ns.get('__path__', [])) "
            "if ns.get('__path__') is not None else None}\n"
            "except BaseException as exc:\n"
            "    _wot_result['data'] = {'name': name, 'ok': False, "
            "'error': repr(exc)}\n" % name
        )

    def module_probe(self, module_name):
        name = self.validate_name(module_name)
        return self._probe(
            "import importlib, types\n"
            "module = importlib.import_module(%r)\n"
            "ns = getattr(module, '__dict__', {})\n"
            "items = []\n"
            "for key in sorted(ns.keys()):\n"
            "    value = ns[key]\n"
            "    typ = type(value)\n"
            "    items.append({'name': key, 'type': typ.__name__, "
            "'module': getattr(typ, '__module__', None), "
            "'repr': repr(value)[:1000]})\n"
            "_wot_result['data'] = {'name': %r, 'file': ns.get('__file__'), "
            "'package': ns.get('__package__'), "
            "'path': list(ns.get('__path__', [])) "
            "if ns.get('__path__') is not None else None, "
            "'members': items}\n" % (name, name)
        )

    def class_probe(self, qualified_name):
        name = self.validate_name(qualified_name)
        return self._probe(
            "import importlib, inspect\n"
            "parts = %r.split('.')\n"
            "obj = importlib.import_module(parts[0])\n"
            "for part in parts[1:]: obj = getattr(obj, part)\n"
            "if not inspect.isclass(obj):\n"
            "    raise TypeError('Target is not a class/type')\n"
            "def safe_dict(cls):\n"
            "    try: return dict(cls.__dict__)\n"
            "    except Exception: return {}\n"
            "try: mro = inspect.getmro(obj)\n"
            "except Exception: mro = getattr(obj, '__mro__', None)\n"
            "bases = getattr(obj, '__bases__', ())\n"
            "members = []\n"
            "for owner in (mro or (obj,)):\n"
            "    for key, value in safe_dict(owner).items():\n"
            "        members.append({'owner': getattr(owner, '__name__', repr(owner)), "
            "'name': key, 'type': type(value).__name__, "
            "'repr': repr(value)[:500]})\n"
            "try: subclasses = [repr(x) for x in obj.__subclasses__()]\n"
            "except Exception: subclasses = []\n"
            "_wot_result['data'] = {'name': %r, "
            "'module': getattr(obj, '__module__', None), "
            "'bases': [repr(x) for x in bases], "
            "'mro': [repr(x) for x in mro] if mro else [], "
            "'subclasses_live': subclasses, 'members': members}\n"
            % (name, name)
        )

    def object_probe(self, qualified_name, include_values=False):
        name = self.validate_name(qualified_name)
        body = (
            "import importlib, inspect\n"
            "parts = %r.split('.')\n"
            "obj = importlib.import_module(parts[0])\n"
            "for part in parts[1:]: obj = getattr(obj, part)\n"
            "result = {'name': %r, 'type': type(obj).__name__, "
            "'type_module': getattr(type(obj), '__module__', None), "
            "'class': repr(type(obj)), 'dir': [], 'dict': None}\n"
            "try: result['dir'] = sorted(dir(obj))\n"
            "except Exception as exc: result['dir_error'] = repr(exc)\n"
            "try: result['dict'] = dict(getattr(obj, '__dict__', {}))\n"
            "except Exception as exc: result['dict_error'] = repr(exc)\n"
            "if %s:\n"
            "    values = {}\n"
            "    for key in result['dir']:\n"
            "        try:\n"
            "            value = getattr(obj, key)\n"
            "            values[key] = {'type': type(value).__name__, "
            "'repr': repr(value)[:500]}\n"
            "        except BaseException as exc:\n"
            "            values[key] = {'error': repr(exc)}\n"
            "    result['values'] = values\n"
            "_wot_result['data'] = result\n"
            % (name, name, "True" if include_values else "False")
        )
        return self._probe(body)

    def function_probe(self, qualified_name, include_source=False):
        name = self.validate_name(qualified_name)
        body = (
            "import importlib, inspect, types\n"
            "parts = %r.split('.')\n"
            "obj = importlib.import_module(parts[0])\n"
            "for part in parts[1:]: obj = getattr(obj, part)\n"
            "result = {'name': %r, 'type': type(obj).__name__, "
            "'module': getattr(obj, '__module__', None), "
            "'doc': getattr(obj, '__doc__', None)}\n"
            "code = getattr(obj, 'func_code', getattr(obj, '__code__', None))\n"
            "if code is not None:\n"
            "    result['code'] = {'name': getattr(code, 'co_name', None), "
            "'filename': getattr(code, 'co_filename', None), "
            "'firstlineno': getattr(code, 'co_firstlineno', None), "
            "'argcount': getattr(code, 'co_argcount', None), "
            "'varnames': list(getattr(code, 'co_varnames', ())), "
            "'names': list(getattr(code, 'co_names', ())), "
            "'constants': [repr(x)[:500] for x in getattr(code, 'co_consts', ())], "
            "'flags': getattr(code, 'co_flags', None)}\n"
            "try:\n"
            "    spec = inspect.getargspec(obj)\n"
            "    result['args'] = {'args': list(spec.args), "
            "'varargs': spec.varargs, 'keywords': spec.keywords, "
            "'defaults': repr(spec.defaults)}\n"
            "except Exception as exc: result['args_error'] = repr(exc)\n"
            "try:\n"
            "    closure = getattr(obj, 'func_closure', getattr(obj, '__closure__', None))\n"
            "    result['closure'] = [repr(c.cell_contents)[:500] for c in closure] "
            "if closure else []\n"
            "except Exception as exc: result['closure_error'] = repr(exc)\n"
            "if %s:\n"
            "    try: result['source'] = inspect.getsource(obj)\n"
            "    except Exception as exc: result['source_error'] = repr(exc)\n"
            "_wot_result['data'] = result\n"
            % (name, name, "True" if include_source else "False")
        )
        return self._probe(body)

    def source_probe(self, qualified_name):
        name = self.validate_name(qualified_name)
        return self._probe(
            "import importlib, inspect\n"
            "parts = %r.split('.')\n"
            "obj = importlib.import_module(parts[0])\n"
            "for part in parts[1:]: obj = getattr(obj, part)\n"
            "result = {}\n"
            "for label, func in (('source', inspect.getsource), "
            "('file', inspect.getsourcefile), ('module_file', inspect.getfile)):\n"
            "    try: result[label] = func(obj)\n"
            "    except Exception as exc: result[label + '_error'] = repr(exc)\n"
            "_wot_result['data'] = result\n" % name
        )

    def package_probe(self, package_name):
        name = self.validate_name(package_name)
        return self._probe(
            "import importlib, pkgutil\n"
            "pkg = importlib.import_module(%r)\n"
            "paths = list(getattr(pkg, '__path__', []))\n"
            "items = []\n"
            "for path in paths:\n"
            "    for item in pkgutil.iter_modules([path]):\n"
            "        items.append({'name': item[1], 'is_package': bool(item[2]), "
            "'finder': repr(item[0])})\n"
            "_wot_result['data'] = {'name': %r, 'paths': paths, "
            "'children': items}\n" % (name, name)
        )

    def globals_probe(self, module_name):
        name = self.validate_name(module_name)
        return self._probe(
            "import importlib\n"
            "mod = importlib.import_module(%r)\n"
            "ns = getattr(mod, '__dict__', {})\n"
            "_wot_result['data'] = {'globals': sorted(ns.keys()), "
            "'builtins': sorted(ns.get('__builtins__', {}).keys()) "
            "if isinstance(ns.get('__builtins__'), dict) else []}\n" % name
        )

    def build_level_probe(self, level, target=None, options=None):
        """Return a probe constrained to one of the eight research depths."""
        if level not in LEVEL_NAMES:
            raise ValueError("Unknown research level: %s" % level)
        options = options or {}
        if level == LEVEL_NAMES[0]:
            return self.sys_path_probe()
        if level == LEVEL_NAMES[1]:
            return self.loaded_modules_probe()
        if not target:
            raise ValueError("This research level requires a target")
        if level == LEVEL_NAMES[2]:
            return self.package_probe(target)
        if level == LEVEL_NAMES[3]:
            return self.module_probe(target)
        if level == LEVEL_NAMES[4]:
            return self.class_probe(target)
        if level == LEVEL_NAMES[5]:
            return self.object_probe(target, bool(options.get("evaluate_values")))
        if level == LEVEL_NAMES[6]:
            return self.function_probe(target, bool(options.get("include_source")))
        return self.source_probe(target)

    def inventory_sequence(self):
        """Return the safe baseline probes in the required execution order."""
        return (
            ("capabilities", self.capabilities_probe()),
            ("sys_path", self.sys_path_probe()),
            ("loaded_modules", self.loaded_modules_probe()),
            ("module_candidates", self.module_candidates_probe()),
        )

    def execute_sequence(self, operations):
        """Execute a sequence strictly one request at a time."""
        results = []
        for name, source in operations:
            result = self.run_probe(source)
            results.append({"operation": name, "result": result})
            if not result.get("ok", False):
                break
        return results

    def health(self):
        transport = self.transport
        return {
            "connected": bool(transport and getattr(transport, "connected", False)),
            "sequence": self.sequence,
            "transport": type(transport).__name__ if transport else None,
        }


    def module_inventory_probe(self):
        """Classify loaded modules and discover importable candidates without importing them."""
        return self._probe(
            "import sys, pkgutil\n"
            "loaded = []\n"
            "loaded_names = set(sys.modules.keys())\n"
            "package_paths = []\n"
            "for name in sorted(loaded_names):\n"
            "    module = sys.modules.get(name)\n"
            "    if module is None: continue\n"
            "    ns = getattr(module, '__dict__', {})\n"
            "    path = ns.get('__path__')\n"
            "    if path is not None:\n"
            "        try: package_paths.extend(list(path))\n"
            "        except Exception: pass\n"
            "    loaded.append({'name': name, 'file': ns.get('__file__'), "
            "'package': ns.get('__package__'), 'is_package': path is not None, "
            "'path': list(path) if path is not None else None})\n"
            "search_paths = []\n"
            "for path in list(sys.path) + package_paths:\n"
            "    if path not in search_paths: search_paths.append(path)\n"
            "found = {}\n"
            "for path in search_paths:\n"
            "    try:\n"
            "        for item in pkgutil.iter_modules([path]):\n"
            "            name = item[1]\n"
            "            if name not in found:\n"
            "                found[name] = {'name': name, 'is_package': bool(item[2]), "
            "'finder': repr(item[0]), 'search_path': path}\n"
            "    except Exception: pass\n"
            "candidates = [found[key] for key in sorted(found.keys())]\n"
            "_wot_result['data'] = {'loaded': loaded, "
            "'loaded_names': sorted(list(loaded_names)), "
            "'candidates': candidates, "
            "'unloaded_names': [x['name'] for x in candidates "
            "if x['name'] not in loaded_names], "
            "'search_paths': search_paths}\n"
        )

    def scan_module_probe(self, module_name, import_if_needed=False):
        """Import one module if requested and inspect its namespace in the same REPL call."""
        name = self.validate_name(module_name)
        body = (
            "import sys, importlib, traceback\n"
            "name = %r\n"
            "was_loaded = name in sys.modules\n"
            "result = {'name': name, 'was_loaded': was_loaded, "
            "'imported_now': False, 'import_ok': False}\n"
            "try:\n"
            "    if not was_loaded and %s:\n"
            "        module = importlib.import_module(name)\n"
            "        result['imported_now'] = True\n"
            "    elif was_loaded:\n"
            "        module = sys.modules.get(name)\n"
            "    else:\n"
            "        raise RuntimeError('Module is not loaded and import was not requested')\n"
            "    ns = getattr(module, '__dict__', {})\n"
            "    result.update({'import_ok': True, 'file': ns.get('__file__'), "
            "'package': ns.get('__package__'), "
            "'path': list(ns.get('__path__', [])) "
            "if ns.get('__path__') is not None else None, "
            "'module_type': type(module).__name__, 'members': []})\n"
            "    for key in sorted(ns.keys()):\n"
            "        value = ns[key]\n"
            "        value_type = type(value)\n"
            "        result['members'].append({'name': key, "
            "'type': value_type.__name__, "
            "'type_module': getattr(value_type, '__module__', None), "
            "'callable': callable(value), 'repr': repr(value)[:600]})\n"
            "except BaseException as exc:\n"
            "    result['import_error'] = repr(exc)\n"
            "    result['traceback'] = traceback.format_exc()\n"
            "    result['import_ok'] = False\n"
            "_wot_result['data'] = result\n"
            % (name, "True" if import_if_needed else "False")
        )
        return self._probe(body)

    def packed_section_discovery_probe(self):
        """Locate PackedSection-like types and APIs without invoking arbitrary properties."""
        return self._probe(
            "import sys\n"
            "hits = []\n"
            "for module_name, module in sorted(sys.modules.items()):\n"
            "    if module is None: continue\n"
            "    ns = getattr(module, '__dict__', {})\n"
            "    for key, value in ns.items():\n"
            "        type_name = getattr(value, '__name__', type(value).__name__)\n"
            "        label = str(key) + ' ' + str(type_name) + ' ' + str(module_name)\n"
            "        if 'packedsection' in label.lower() or "
            "'datasection' in label.lower() or "
            "('section' in label.lower() and 'resmgr' in module_name.lower()):\n"
            "            try: members = sorted(dict(value.__dict__).keys())\n"
            "            except Exception: members = []\n"
            "            hits.append({'module': module_name, 'name': key, "
            "'type': type(value).__name__, 'qualified_type': "
            "str(getattr(value, '__module__', '')) + '.' + str(type_name), "
            "'members': members[:500], 'repr': repr(value)[:500]})\n"
            "_wot_result['data'] = {'hits': hits, "
            "'loaded_modules': [x for x in sorted(sys.modules.keys()) "
            "if 'resmgr' in x.lower() or 'bigworld' in x.lower()]}\n"
        )

    def packed_section_probe(self, qualified_name, max_items=1000):
        """Read a PackedSection/DataSection-like object using bounded public enumerators."""
        name = self.validate_name(qualified_name)
        max_items = max(1, min(int(max_items), 5000))
        body = (
            "import importlib\n"
            "parts = %r.split('.')\n"
            "obj = importlib.import_module(parts[0])\n"
            "for part in parts[1:]: obj = getattr(obj, part)\n"
            "result = {'target': %r, 'type': type(obj).__name__, "
            "'type_module': getattr(type(obj), '__module__', None), "
            "'dir': [], 'keys': None, 'items': None, 'children': None, "
            "'read_methods': {}}\n"
            "try: result['dir'] = sorted(dir(obj))\n"
            "except Exception as exc: result['dir_error'] = repr(exc)\n"
            "for method_name in ('keys', 'items', 'values', 'children'):\n"
            "    try:\n"
            "        method = getattr(obj, method_name)\n"
            "        if callable(method):\n"
            "            value = method()\n"
            "            try: value = list(value)\n"
            "            except Exception: value = repr(value)\n"
            "            if isinstance(value, list):\n"
            "                value = [repr(x)[:1000] for x in value[:%d]]\n"
            "            result[method_name] = value\n"
            "    except Exception as exc:\n"
            "        result[method_name + '_error'] = repr(exc)\n"
            "for method_name in ('asString', 'asInt', 'asLong', 'asFloat', "
            "'asBool', 'asBinary', 'asBlob', 'readString', 'readInt', "
            "'readFloat', 'readBool'):\n"
            "    try:\n"
            "        method = getattr(obj, method_name)\n"
            "        result['read_methods'][method_name] = "
            "{'callable': callable(method), 'repr': repr(method)[:300]}\n"
            "    except Exception as exc:\n"
            "        result['read_methods'][method_name] = {'error': repr(exc)}\n"
            "result['repr'] = repr(obj)[:2000]\n"
            "_wot_result['data'] = result\n"
            % (name, name, max_items)
        )
        return self._probe(body)

    def inventory_sequence(self):
        """Capture runtime capabilities, import paths, loaded modules and candidates."""
        return (
            ("capabilities", self.capabilities_probe()),
            ("sys_path", self.sys_path_probe()),
            ("module_inventory", self.module_inventory_probe()),
            ("packed_section_discovery", self.packed_section_discovery_probe()),
        )
