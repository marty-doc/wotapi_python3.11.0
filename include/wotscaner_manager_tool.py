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
            ("module_inventory", self.module_inventory_probe()),
            ("packed_section_discovery", self.packed_section_discovery_probe()),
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
        """Inventory loaded modules and discover modules in Python and BigWorld resource paths."""
        return self._probe(
            "import sys, pkgutil, os, traceback, re\n"
            "loaded = []\n"
            "loaded_names = set(sys.modules.keys())\n"
            "for module_name in sorted(loaded_names):\n"
            "    module = sys.modules.get(module_name)\n"
            "    namespace = getattr(module, '__dict__', {}) if module is not None else {}\n"
            "    package_path = namespace.get('__path__')\n"
            "    try: package_path = list(package_path) if package_path is not None else None\n"
            "    except Exception: package_path = repr(package_path)\n"
            "    loaded.append({'name': module_name, 'file': namespace.get('__file__'), "
            "'package': namespace.get('__package__'), 'path': package_path, "
            "'loader': repr(namespace.get('__loader__'))[:300], "
            "'spec': repr(namespace.get('__spec__'))[:300]})\n"
            "candidates = {}\n"
            "def add_candidate(name, is_package, origin, kind, importable=True):\n"
            "    if not name: return\n"
            "    if any(not re.match(r'^[A-Za-z_][A-Za-z0-9_]*$', part) for part in name.split('.')): return\n"
            "    item = candidates.get(name)\n"
            "    if item is None:\n"
            "        item = {'name': name, 'is_package': bool(is_package), "
            "'origins': [], 'kinds': [], 'importable': bool(importable)}\n"
            "        candidates[name] = item\n"
            "    item['is_package'] = bool(item['is_package'] or is_package)\n"
            "    if origin not in item['origins']: item['origins'].append(origin)\n"
            "    if kind not in item['kinds']: item['kinds'].append(kind)\n"
            "    item['importable'] = bool(item['importable'] or importable)\n"
            "for search_path in list(sys.path):\n"
            "    try:\n"
            "        for found in pkgutil.iter_modules([search_path]):\n"
            "            module_name = found[1]\n"
            "            add_candidate(module_name, bool(found[2]), "
            "{'path': search_path, 'finder': repr(found[0])[:300]}, "
            "'pkgutil', True)\n"
            "    except Exception:\n"
            "        pass\n"
            "resource_report = {'available': False, 'roots': [], 'directories': 0, "
            "'files': 0, 'errors': [], 'truncated': False}\n"
            "try:\n"
            "    ResMgr = sys.modules.get('ResMgr')\n"
            "    if ResMgr is None: raise ImportError('ResMgr is not loaded; discovery will not bootstrap it')\n"
            "    resource_report['available'] = True\n"
            "    roots = []\n"
            "    for entry in list(sys.path):\n"
            "        if isinstance(entry, basestring) and entry not in roots:\n"
            "            try:\n"
            "                if ResMgr.isDir(entry): roots.append(entry)\n"
            "            except Exception: pass\n"
            "    for module_name in sorted(loaded_names):\n"
            "        module = sys.modules.get(module_name)\n"
            "        namespace = getattr(module, '__dict__', {}) if module is not None else {}\n"
            "        package_path = namespace.get('__path__')\n"
            "        if package_path is not None:\n"
            "            try:\n"
            "                for entry in list(package_path):\n"
            "                    if entry not in roots and ResMgr.isDir(entry): roots.append(entry)\n"
            "            except Exception: pass\n"
            "    resource_report['roots'] = list(roots)\n"
            "    visited = set()\n"
            "    max_directories = 30000\n"
            "    max_files = 250000\n"
            "    max_depth = 32\n"
            "    def walk_resource(root, relative, candidate_prefix, depth):\n"
            "        if depth > max_depth or len(visited) >= max_directories:\n"
            "            resource_report['truncated'] = True\n"
            "            return\n"
            "        current_path = root.rstrip('/')\n"
            "        if relative: current_path = current_path + '/' + relative\n"
            "        if current_path in visited: return\n"
            "        visited.add(current_path)\n"
            "        try:\n"
            "            section = ResMgr.openSection(current_path)\n"
            "            if section is None: return\n"
            "            names = list(section.keys())\n"
            "        except Exception as exc:\n"
            "            if len(resource_report['errors']) < 200:\n"
            "                resource_report['errors'].append({'path': current_path, 'error': repr(exc)})\n"
            "            return\n"
            "        resource_report['directories'] += 1\n"
            "        name_set = set([str(x) for x in names])\n"
            "        has_init = ('__init__.py' in name_set or '__init__.pyc' in name_set "
            "or '__init__.pyo' in name_set)\n"
            "        if relative and has_init and candidate_prefix:\n"
            "            add_candidate(candidate_prefix, True, "
            "{'path': current_path, 'package_init': True}, 'resmgr', True)\n"
            "        active_prefix = candidate_prefix if (not relative or has_init) else None\n"
            "        for child_name in names:\n"
            "            if resource_report['files'] >= max_files:\n"
            "                resource_report['truncated'] = True\n"
            "                break\n"
            "            child_name = str(child_name)\n"
            "            child_path = current_path.rstrip('/') + '/' + child_name\n"
            "            try: is_directory = bool(ResMgr.isDir(child_path))\n"
            "            except Exception: is_directory = False\n"
            "            if is_directory:\n"
            "                if active_prefix is None: child_prefix = None\n"
            "                elif active_prefix: child_prefix = active_prefix + '.' + child_name\n"
            "                else: child_prefix = child_name\n"
            "                child_relative = relative + '/' + child_name if relative else child_name\n"
            "                walk_resource(root, child_relative, child_prefix, depth + 1)\n"
            "                continue\n"
            "            try: is_file = bool(ResMgr.isFile(child_path))\n"
            "            except Exception: is_file = False\n"
            "            if not is_file: continue\n"
            "            resource_report['files'] += 1\n"
            "            lower_name = child_name.lower()\n"
            "            if lower_name in ('__init__.py', '__init__.pyc', '__init__.pyo'):\n"
            "                continue\n"
            "            extension = os.path.splitext(lower_name)[1]\n"
            "            if extension not in ('.py', '.pyc', '.pyo', '.pyd', '.so'):\n"
            "                continue\n"
            "            if active_prefix is None: continue\n"
            "            short_name = child_name.rsplit('.', 1)[0]\n"
            "            full_name = active_prefix + '.' + short_name if active_prefix else short_name\n"
            "            native_extension = extension in ('.pyd', '.so')\n"
            "            add_candidate(full_name, False, "
            "{'path': child_path, 'extension': extension}, 'resmgr', "
            "not native_extension)\n"
            "    for root in roots:\n"
            "        walk_resource(root, '', '', 0)\n"
            "except Exception as exc:\n"
            "    resource_report['error'] = repr(exc)\n"
            "candidate_list = [candidates[key] for key in sorted(candidates.keys())]\n"
            "for item in candidate_list:\n"
            "    item['loaded'] = item['name'] in loaded_names\n"
            "    item['unloaded'] = not item['loaded']\n"
            "_wot_result['data'] = {'loaded': loaded, "
            "'loaded_names': sorted(list(loaded_names)), "
            "'candidates': candidate_list, "
            "'unloaded_names': [x['name'] for x in candidate_list if not x['loaded']], "
            "'resource_discovery': resource_report, "
            "'sys_path': list(sys.path), "
            "'meta_path': [repr(x)[:300] for x in sys.meta_path], "
            "'path_hooks': [repr(x)[:300] for x in sys.path_hooks], "
            "'path_importer_cache': dict((str(k), repr(v)[:300]) "
            "for k, v in sys.path_importer_cache.items())}\n"
        )

    def scan_module_probe(self, module_name, import_if_needed=False):
        """Import exactly one module when requested, then inventory its namespace."""
        name = self.validate_name(module_name)
        body = (
            "import sys, importlib, inspect, types, traceback\n"
            "name = %r\n"
            "before = set(sys.modules.keys())\n"
            "was_loaded = name in sys.modules\n"
            "result = {'name': name, 'was_loaded': was_loaded, "
            "'import_attempted': bool(%s and not was_loaded), 'imported_now': False, "
            "'import_ok': False, 'members': [], "
            "'import_side_effects_possible': bool(%s and not was_loaded), "
            "'bigworld_pyc_write_possible': bool(%s and not was_loaded)}\n"
            "try:\n"
            "    if was_loaded:\n"
            "        module = sys.modules.get(name)\n"
            "    elif %s:\n"
            "        importer = getattr(importlib, 'import_module', None)\n"
            "        if importer is not None:\n"
            "            module = importer(name)\n"
            "        else:\n"
            "            module = __import__(name, globals(), locals(), ['*'])\n"
            "        result['imported_now'] = True\n"
            "    else:\n"
            "        raise ImportError('Module is not loaded; import_if_needed is false')\n"
            "    namespace = getattr(module, '__dict__', {})\n"
            "    result.update({'import_ok': True, 'file': namespace.get('__file__'), "
            "'package': namespace.get('__package__'), "
            "'path': list(namespace.get('__path__', [])) "
            "if namespace.get('__path__') is not None else None, "
            "'loader': repr(namespace.get('__loader__'))[:500], "
            "'doc': (namespace.get('__doc__') or '')[:2000], "
            "'member_total': len(namespace)})\n"
            "    limit = 12000\n"
            "    for key in sorted(namespace.keys())[:limit]:\n"
            "        value = namespace[key]\n"
            "        value_type = type(value)\n"
            "        kind = 'data'\n"
            "        try:\n"
            "            if inspect.ismodule(value): kind = 'module'\n"
            "            elif inspect.isclass(value): kind = 'class'\n"
            "            elif inspect.isfunction(value): kind = 'function'\n"
            "            elif inspect.ismethod(value): kind = 'method'\n"
            "            elif inspect.isbuiltin(value): kind = 'builtin'\n"
            "            elif callable(value): kind = 'callable'\n"
            "        except Exception: pass\n"
            "        try: object_name = getattr(value, '__name__', None)\n"
            "        except Exception: object_name = None\n"
            "        try: object_module = getattr(value, '__module__', None)\n"
            "        except Exception: object_module = None\n"
            "        try: doc = getattr(value, '__doc__', None)\n"
            "        except Exception: doc = None\n"
            "        result['members'].append({'name': key, 'kind': kind, "
            "'type': value_type.__name__, "
            "'type_module': getattr(value_type, '__module__', None), "
            "'object_name': object_name, 'object_module': object_module, "
            "'callable': callable(value), 'doc': doc[:1000] if isinstance(doc, basestring) else None})\n"
            "    result['members_truncated'] = len(namespace) > limit\n"
            "except BaseException as exc:\n"
            "    result['import_error'] = repr(exc)\n"
            "    result['traceback'] = traceback.format_exc()\n"
            "    result['import_ok'] = False\n"
            "result['newly_loaded_modules'] = sorted(list(set(sys.modules.keys()) - before))\n"
            "_wot_result['data'] = result\n"
            % (name, "True" if import_if_needed else "False",
               "True" if import_if_needed else "False",
               "True" if import_if_needed else "False")
        )
        return self._probe(body)

    def packed_section_discovery_probe(self):
        """Discover the ResMgr DataSection interface and resource roots."""
        return self._probe(
            "import sys\n"
            "ResMgr = sys.modules.get('ResMgr')\n"
            "if ResMgr is None: raise ImportError('ResMgr is not loaded')\n"
            "root = getattr(ResMgr, 'root', None)\n"
            "root_info = {'available': root is not None}\n"
            "if root is not None:\n"
            "    root_info['type'] = type(root).__name__\n"
            "    try: root_info['child_count'] = len(root)\n"
            "    except Exception as exc: root_info['child_count_error'] = repr(exc)\n"
            "    try: root_info['keys'] = list(root.keys())[:500]\n"
            "    except Exception as exc: root_info['keys_error'] = repr(exc)\n"
            "    try: root_info['api'] = sorted(dir(root))\n"
            "    except Exception: root_info['api'] = []\n"
            "module_api = sorted([x for x in dir(ResMgr) if not x.startswith('_')])\n"
            "paths = []\n"
            "for path in list(sys.path):\n"
            "    try: is_dir = bool(ResMgr.isDir(path))\n"
            "    except Exception: is_dir = False\n"
            "    paths.append({'path': path, 'is_resource_directory': is_dir})\n"
            "_wot_result['data'] = {'resmgr_api': module_api, 'root': root_info, "
            "'resource_paths': paths, "
            "'data_section_python_type': getattr(getattr(ResMgr, 'DataSection', None), "
            "'__name__', None), "
            "'data_section_value_api': ['asString', 'asWideString', 'asInt', 'asInt64', "
            "'asFloat', 'asBool', 'asVector2', 'asVector3', 'asVector4', 'asMatrix', "
            "'asBinary', 'asBlob'], "
            "'data_section_child_api': ['keys', 'items', 'values', 'child', 'childName', "
            "'has_key', 'readString', 'readInt', 'readInt64', 'readFloat', 'readBool', "
            "'readVector2', 'readVector3', 'readVector4', 'readMatrix', 'readBlob', "
            "'readStrings', 'readWideStrings', 'readInts', 'readFloats', "
            "'readVector2s', 'readVector3s', 'readVector4s'], "
            "'packed_backend_note': 'PackedSection is a native DataSection implementation; "
            "the Python wrapper may expose only ResMgr.DataSection, not a separate PackedSection class.'}\n"
        )

    def packed_section_probe(self, resource_path, max_items=1000,
                             max_depth=5, include_binary=False):
        """Read a resource through DataSection; preserve duplicate child keys and typed values."""
        path = resource_path or ""
        if not isinstance(path, str) or len(path) > 2048:
            raise ValueError("Invalid resource path")
        max_items = max(1, min(int(max_items), 10000))
        max_depth = max(0, min(int(max_depth), 20))
        body = (
            "import ResMgr, hashlib, base64, traceback\n"
            "resource_path = %r\n"
            "max_items = %d\n"
            "max_depth = %d\n"
            "include_binary = %s\n"
            "section = ResMgr.root if not resource_path else ResMgr.openSection(resource_path)\n"
            "if section is None: raise IOError('Resource not found: ' + resource_path)\n"
            "budget = [max_items]\n"
            "value_names = ('asString', 'asWideString', 'asInt', 'asInt64', "
            "'asFloat', 'asBool', 'asVector2', 'asVector3', 'asVector4', "
            "'asMatrix', 'asBlob')\n"
            "def safe_value(value):\n"
            "    if isinstance(value, (str, unicode)):\n"
            "        return value[:4000]\n"
            "    try:\n"
            "        if isinstance(value, (int, long, float, bool)) or value is None:\n"
            "            return value\n"
            "    except NameError: pass\n"
            "    return repr(value)[:1000]\n"
            "def inspect_node(node, node_path, depth):\n"
            "    result = {'path': node_path, 'type': type(node).__name__, "
            "'depth': depth, 'name': None, 'child_count': 0, "
            "'children': [], 'values': {}, 'errors': {}}\n"
            "    try: result['name'] = getattr(node, 'name')\n"
            "    except Exception as exc: result['errors']['name'] = repr(exc)\n"
            "    try: count = len(node)\n"
            "    except Exception as exc:\n"
            "        count = 0\n"
            "        result['errors']['length'] = repr(exc)\n"
            "    result['child_count'] = count\n"
            "    try: result['keys'] = list(node.keys())[:max_items]\n"
            "    except Exception as exc: result['errors']['keys'] = repr(exc)\n"
            "    for attr in value_names:\n"
            "        try:\n"
            "            value = getattr(node, attr)\n"
            "            if callable(value): continue\n"
            "            result['values'][attr] = safe_value(value)\n"
            "        except Exception as exc:\n"
            "            result['errors'][attr] = repr(exc)\n"
            "    if include_binary:\n"
            "        for attr in ('asBinary', 'asBlob'):\n"
            "            try:\n"
            "                raw = getattr(node, attr)\n"
            "                if callable(raw): continue\n"
            "                if isinstance(raw, (str, unicode)):\n"
            "                    raw_bytes = raw.encode('utf-8') if isinstance(raw, unicode) else raw\n"
            "                    result[attr + '_binary'] = {'length': len(raw_bytes), "
            "'sha1': hashlib.sha1(raw_bytes).hexdigest(), "
            "'preview_base64': base64.b64encode(raw_bytes[:192])}\n"
            "            except Exception as exc:\n"
            "                result['errors'][attr + '_binary'] = repr(exc)\n"
            "    if depth >= max_depth or budget[0] <= 0:\n"
            "        if count: result['children_truncated'] = True\n"
            "        return result\n"
            "    processed_children = 0\n"
            "    while processed_children < count and budget[0] > 0:\n"
            "        index = processed_children\n"
            "        processed_children += 1\n"
            "        budget[0] -= 1\n"
            "        try:\n"
            "            child_name = node.childName(index)\n"
            "        except Exception:\n"
            "            try: child_name = result.get('keys', [])[index]\n"
            "            except Exception: child_name = '<child_%d>' % index\n"
            "        try: child = node.child(index)\n"
            "        except Exception as exc:\n"
            "            result['children'].append({'index': index, 'name': child_name, "
            "'error': repr(exc)})\n"
            "            continue\n"
            "        if child is None:\n"
            "            result['children'].append({'index': index, 'name': child_name, "
            "'error': 'child() returned None'})\n"
            "            continue\n"
            "        child_path = node_path + '/' + str(child_name)\n"
            "        result['children'].append({'index': index, 'name': child_name, "
            "'node': inspect_node(child, child_path, depth + 1)})\n"
            "    if processed_children < count: result['children_truncated'] = True\n"
            "    return result\n"
            "data = inspect_node(section, resource_path or '/', 0)\n"
            "_wot_result['data'] = {'resource_path': resource_path, "
            "'backend': 'ResMgr DataSection API (concrete native backend may be PackedSection)', "
            "'max_items': max_items, 'max_depth': max_depth, "
            "'remaining_node_budget': budget[0], 'tree': data}\n"
            % (path, max_items, max_depth,
               "True" if include_binary else "False")
        )
        return self._probe(body)
    def scan_module_probe(self, module_name, import_if_needed=False):
        """Import exactly one module when requested, then inventory its namespace."""
        name = self.validate_name(module_name)
        body = (
            "import sys, importlib, inspect, types, traceback\n"
            "name = %r\n"
            "before = set(sys.modules.keys())\n"
            "was_loaded = name in sys.modules\n"
            "result = {'name': name, 'was_loaded': was_loaded, "
            "'import_attempted': bool(%s), 'imported_now': False, "
            "'import_ok': False, 'members': [], "
            "'import_side_effects_possible': True, "
            "'bigworld_pyc_write_possible': True}\n"
            "try:\n"
            "    if was_loaded:\n"
            "        module = sys.modules.get(name)\n"
            "    elif %s:\n"
            "        importer = getattr(importlib, 'import_module', None)\n"
            "        if importer is not None:\n"
            "            module = importer(name)\n"
            "        else:\n"
            "            module = __import__(name, globals(), locals(), ['*'])\n"
            "        result['imported_now'] = True\n"
            "    else:\n"
            "        raise ImportError('Module is not loaded; import_if_needed is false')\n"
            "    namespace = getattr(module, '__dict__', {})\n"
            "    result.update({'import_ok': True, 'file': namespace.get('__file__'), "
            "'package': namespace.get('__package__'), "
            "'path': list(namespace.get('__path__', [])) "
            "if namespace.get('__path__') is not None else None, "
            "'loader': repr(namespace.get('__loader__'))[:500], "
            "'doc': (namespace.get('__doc__') or '')[:2000], "
            "'member_total': len(namespace)})\n"
            "    limit = 12000\n"
            "    for key in sorted(namespace.keys())[:limit]:\n"
            "        value = namespace[key]\n"
            "        value_type = type(value)\n"
            "        kind = 'data'\n"
            "        try:\n"
            "            if inspect.ismodule(value): kind = 'module'\n"
            "            elif inspect.isclass(value): kind = 'class'\n"
            "            elif inspect.isfunction(value): kind = 'function'\n"
            "            elif inspect.ismethod(value): kind = 'method'\n"
            "            elif inspect.isbuiltin(value): kind = 'builtin'\n"
            "            elif callable(value): kind = 'callable'\n"
            "        except Exception: pass\n"
            "        try: object_name = getattr(value, '__name__', None)\n"
            "        except Exception: object_name = None\n"
            "        try: object_module = getattr(value, '__module__', None)\n"
            "        except Exception: object_module = None\n"
            "        try: doc = getattr(value, '__doc__', None)\n"
            "        except Exception: doc = None\n"
            "        result['members'].append({'name': key, 'kind': kind, "
            "'type': value_type.__name__, "
            "'type_module': getattr(value_type, '__module__', None), "
            "'object_name': object_name, 'object_module': object_module, "
            "'callable': callable(value), 'doc': doc[:1000] if isinstance(doc, basestring) else None})\n"
            "    result['members_truncated'] = len(namespace) > limit\n"
            "except BaseException as exc:\n"
            "    result['import_error'] = repr(exc)\n"
            "    result['traceback'] = traceback.format_exc()\n"
            "    result['import_ok'] = False\n"
            "result['newly_loaded_modules'] = sorted(list(set(sys.modules.keys()) - before))\n"
            "_wot_result['data'] = result\n"
            % (name, "True" if import_if_needed else "False",
               "True" if import_if_needed else "False")
        )
        return self._probe(body)

    def packed_section_discovery_probe(self):
        """Discover the ResMgr DataSection interface and resource roots."""
        return self._probe(
            "import sys\n"
            "ResMgr = sys.modules.get('ResMgr')\n"
            "if ResMgr is None: raise ImportError('ResMgr is not loaded')\n"
            "root = getattr(ResMgr, 'root', None)\n"
            "root_info = {'available': root is not None}\n"
            "if root is not None:\n"
            "    root_info['type'] = type(root).__name__\n"
            "    try: root_info['child_count'] = len(root)\n"
            "    except Exception as exc: root_info['child_count_error'] = repr(exc)\n"
            "    try: root_info['keys'] = list(root.keys())[:500]\n"
            "    except Exception as exc: root_info['keys_error'] = repr(exc)\n"
            "    try: root_info['api'] = sorted(dir(root))\n"
            "    except Exception: root_info['api'] = []\n"
            "module_api = sorted([x for x in dir(ResMgr) if not x.startswith('_')])\n"
            "paths = []\n"
            "for path in list(sys.path):\n"
            "    try: is_dir = bool(ResMgr.isDir(path))\n"
            "    except Exception: is_dir = False\n"
            "    paths.append({'path': path, 'is_resource_directory': is_dir})\n"
            "_wot_result['data'] = {'resmgr_api': module_api, 'root': root_info, "
            "'resource_paths': paths, "
            "'data_section_python_type': getattr(getattr(ResMgr, 'DataSection', None), "
            "'__name__', None), "
            "'data_section_value_api': ['asString', 'asWideString', 'asInt', 'asInt64', "
            "'asFloat', 'asBool', 'asVector2', 'asVector3', 'asVector4', 'asMatrix', "
            "'asBinary', 'asBlob'], "
            "'data_section_child_api': ['keys', 'items', 'values', 'child', 'childName', "
            "'has_key', 'readString', 'readInt', 'readInt64', 'readFloat', 'readBool', "
            "'readVector2', 'readVector3', 'readVector4', 'readMatrix', 'readBlob', "
            "'readStrings', 'readWideStrings', 'readInts', 'readFloats', "
            "'readVector2s', 'readVector3s', 'readVector4s'], "
            "'packed_backend_note': 'PackedSection is a native DataSection implementation; "
            "the Python wrapper may expose only ResMgr.DataSection, not a separate PackedSection class.'}\n"
        )

    def packed_section_probe(self, resource_path, max_items=1000,
                             max_depth=5, include_binary=False):
        """Read a resource through DataSection; preserve duplicate child keys and typed values."""
        path = resource_path or ""
        if not isinstance(path, str) or len(path) > 2048:
            raise ValueError("Invalid resource path")
        max_items = max(1, min(int(max_items), 10000))
        max_depth = max(0, min(int(max_depth), 20))
        body = (
            "import ResMgr, hashlib, base64, traceback\n"
            "resource_path = %r\n"
            "max_items = %d\n"
            "max_depth = %d\n"
            "include_binary = %s\n"
            "section = ResMgr.root if not resource_path else ResMgr.openSection(resource_path)\n"
            "if section is None: raise IOError('Resource not found: ' + resource_path)\n"
            "budget = [max_items]\n"
            "value_names = ('asString', 'asWideString', 'asInt', 'asInt64', "
            "'asFloat', 'asBool', 'asVector2', 'asVector3', 'asVector4', "
            "'asMatrix', 'asBlob')\n"
            "def safe_value(value):\n"
            "    if isinstance(value, (str, unicode)):\n"
            "        return value[:4000]\n"
            "    try:\n"
            "        if isinstance(value, (int, long, float, bool)) or value is None:\n"
            "            return value\n"
            "    except NameError: pass\n"
            "    return repr(value)[:1000]\n"
            "def inspect_node(node, node_path, depth):\n"
            "    result = {'path': node_path, 'type': type(node).__name__, "
            "'depth': depth, 'name': None, 'child_count': 0, "
            "'children': [], 'values': {}, 'errors': {}}\n"
            "    try: result['name'] = getattr(node, 'name')\n"
            "    except Exception as exc: result['errors']['name'] = repr(exc)\n"
            "    try: count = len(node)\n"
            "    except Exception as exc:\n"
            "        count = 0\n"
            "        result['errors']['length'] = repr(exc)\n"
            "    result['child_count'] = count\n"
            "    try: result['keys'] = list(node.keys())[:max_items]\n"
            "    except Exception as exc: result['errors']['keys'] = repr(exc)\n"
            "    for attr in value_names:\n"
            "        try:\n"
            "            value = getattr(node, attr)\n"
            "            if callable(value): continue\n"
            "            result['values'][attr] = safe_value(value)\n"
            "        except Exception as exc:\n"
            "            result['errors'][attr] = repr(exc)\n"
            "    if include_binary:\n"
            "        for attr in ('asBinary', 'asBlob'):\n"
            "            try:\n"
            "                raw = getattr(node, attr)\n"
            "                if callable(raw): continue\n"
            "                if isinstance(raw, (str, unicode)):\n"
            "                    raw_bytes = raw.encode('utf-8') if isinstance(raw, unicode) else raw\n"
            "                    result[attr + '_binary'] = {'length': len(raw_bytes), "
            "'sha1': hashlib.sha1(raw_bytes).hexdigest(), "
            "'preview_base64': base64.b64encode(raw_bytes[:192])}\n"
            "            except Exception as exc:\n"
            "                result['errors'][attr + '_binary'] = repr(exc)\n"
            "    if depth >= max_depth or budget[0] <= 0:\n"
            "        if count: result['children_truncated'] = True\n"
            "        return result\n"
            "    processed_children = 0\n"
            "    while processed_children < count and budget[0] > 0:\n"
            "        index = processed_children\n"
            "        processed_children += 1\n"
            "        budget[0] -= 1\n"
            "        try:\n"
            "            child_name = node.childName(index)\n"
            "        except Exception:\n"
            "            try: child_name = result.get('keys', [])[index]\n"
            "            except Exception: child_name = '<child_%d>' % index\n"
            "        try: child = node.child(index)\n"
            "        except Exception as exc:\n"
            "            result['children'].append({'index': index, 'name': child_name, "
            "'error': repr(exc)})\n"
            "            continue\n"
            "        if child is None:\n"
            "            result['children'].append({'index': index, 'name': child_name, "
            "'error': 'child() returned None'})\n"
            "            continue\n"
            "        child_path = node_path + '/' + str(child_name)\n"
            "        result['children'].append({'index': index, 'name': child_name, "
            "'node': inspect_node(child, child_path, depth + 1)})\n"
            "    if processed_children < count: result['children_truncated'] = True\n"
            "    return result\n"
            "data = inspect_node(section, resource_path or '/', 0)\n"
            "_wot_result['data'] = {'resource_path': resource_path, "
            "'backend': 'ResMgr DataSection API (concrete native backend may be PackedSection)', "
            "'max_items': max_items, 'max_depth': max_depth, "
            "'remaining_node_budget': budget[0], 'tree': data}\n"
            % (path, max_items, max_depth,
               "True" if include_binary else "False")
        )
        return self._probe(body)
    def scan_module_probe(self, module_name, import_if_needed=False):
        """Import exactly one module when requested, then inventory its namespace."""
        name = self.validate_name(module_name)
        body = (
            "import sys, importlib, inspect, types, traceback\n"
            "name = %r\n"
            "before = set(sys.modules.keys())\n"
            "was_loaded = name in sys.modules\n"
            "result = {'name': name, 'was_loaded': was_loaded, "
            "'import_attempted': bool(%s and not was_loaded), 'imported_now': False, "
            "'import_ok': False, 'members': [], "
            "'import_side_effects_possible': bool(%s and not was_loaded), "
            "'bigworld_pyc_write_possible': bool(%s and not was_loaded)}\n"
            "try:\n"
            "    if was_loaded:\n"
            "        module = sys.modules.get(name)\n"
            "    elif %s:\n"
            "        importer = getattr(importlib, 'import_module', None)\n"
            "        if importer is not None:\n"
            "            module = importer(name)\n"
            "        else:\n"
            "            module = __import__(name, globals(), locals(), ['*'])\n"
            "        result['imported_now'] = True\n"
            "    else:\n"
            "        raise ImportError('Module is not loaded; import_if_needed is false')\n"
            "    namespace = getattr(module, '__dict__', {})\n"
            "    result.update({'import_ok': True, 'file': namespace.get('__file__'), "
            "'package': namespace.get('__package__'), "
            "'path': list(namespace.get('__path__', [])) "
            "if namespace.get('__path__') is not None else None, "
            "'loader': repr(namespace.get('__loader__'))[:500], "
            "'doc': (namespace.get('__doc__') or '')[:2000], "
            "'member_total': len(namespace)})\n"
            "    limit = 12000\n"
            "    for key in sorted(namespace.keys())[:limit]:\n"
            "        value = namespace[key]\n"
            "        value_type = type(value)\n"
            "        kind = 'data'\n"
            "        try:\n"
            "            if inspect.ismodule(value): kind = 'module'\n"
            "            elif inspect.isclass(value): kind = 'class'\n"
            "            elif inspect.isfunction(value): kind = 'function'\n"
            "            elif inspect.ismethod(value): kind = 'method'\n"
            "            elif inspect.isbuiltin(value): kind = 'builtin'\n"
            "            elif callable(value): kind = 'callable'\n"
            "        except Exception: pass\n"
            "        try: object_name = getattr(value, '__name__', None)\n"
            "        except Exception: object_name = None\n"
            "        try: object_module = getattr(value, '__module__', None)\n"
            "        except Exception: object_module = None\n"
            "        try: doc = getattr(value, '__doc__', None)\n"
            "        except Exception: doc = None\n"
            "        result['members'].append({'name': key, 'kind': kind, "
            "'type': value_type.__name__, "
            "'type_module': getattr(value_type, '__module__', None), "
            "'object_name': object_name, 'object_module': object_module, "
            "'callable': callable(value), 'doc': doc[:1000] if isinstance(doc, basestring) else None})\n"
            "    result['members_truncated'] = len(namespace) > limit\n"
            "except BaseException as exc:\n"
            "    result['import_error'] = repr(exc)\n"
            "    result['traceback'] = traceback.format_exc()\n"
            "    result['import_ok'] = False\n"
            "result['newly_loaded_modules'] = sorted(list(set(sys.modules.keys()) - before))\n"
            "_wot_result['data'] = result\n"
            % (name, "True" if import_if_needed else "False",
               "True" if import_if_needed else "False",
               "True" if import_if_needed else "False")
        )
        return self._probe(body)

    def packed_section_discovery_probe(self):
        """Discover the ResMgr DataSection interface and resource roots."""
        return self._probe(
            "import sys\n"
            "ResMgr = sys.modules.get('ResMgr')\n"
            "if ResMgr is None: raise ImportError('ResMgr is not loaded')\n"
            "root = getattr(ResMgr, 'root', None)\n"
            "root_info = {'available': root is not None}\n"
            "if root is not None:\n"
            "    root_info['type'] = type(root).__name__\n"
            "    try: root_info['child_count'] = len(root)\n"
            "    except Exception as exc: root_info['child_count_error'] = repr(exc)\n"
            "    try: root_info['keys'] = list(root.keys())[:500]\n"
            "    except Exception as exc: root_info['keys_error'] = repr(exc)\n"
            "    try: root_info['api'] = sorted(dir(root))\n"
            "    except Exception: root_info['api'] = []\n"
            "module_api = sorted([x for x in dir(ResMgr) if not x.startswith('_')])\n"
            "paths = []\n"
            "for path in list(sys.path):\n"
            "    try: is_dir = bool(ResMgr.isDir(path))\n"
            "    except Exception: is_dir = False\n"
            "    paths.append({'path': path, 'is_resource_directory': is_dir})\n"
            "_wot_result['data'] = {'resmgr_api': module_api, 'root': root_info, "
            "'resource_paths': paths, "
            "'data_section_python_type': getattr(getattr(ResMgr, 'DataSection', None), "
            "'__name__', None), "
            "'data_section_value_api': ['asString', 'asWideString', 'asInt', 'asInt64', "
            "'asFloat', 'asBool', 'asVector2', 'asVector3', 'asVector4', 'asMatrix', "
            "'asBinary', 'asBlob'], "
            "'data_section_child_api': ['keys', 'items', 'values', 'child', 'childName', "
            "'has_key', 'readString', 'readInt', 'readInt64', 'readFloat', 'readBool', "
            "'readVector2', 'readVector3', 'readVector4', 'readMatrix', 'readBlob', "
            "'readStrings', 'readWideStrings', 'readInts', 'readFloats', "
            "'readVector2s', 'readVector3s', 'readVector4s'], "
            "'packed_backend_note': 'PackedSection is a native DataSection implementation; "
            "the Python wrapper may expose only ResMgr.DataSection, not a separate PackedSection class.'}\n"
        )

    def packed_section_probe(self, resource_path, max_items=1000,
                             max_depth=5, include_binary=False):
        """Read a resource through DataSection; preserve duplicate child keys and typed values."""
        path = resource_path or ""
        if not isinstance(path, str) or len(path) > 2048:
            raise ValueError("Invalid resource path")
        max_items = max(1, min(int(max_items), 10000))
        max_depth = max(0, min(int(max_depth), 20))
        body = (
            "import ResMgr, hashlib, base64, traceback\n"
            "resource_path = %r\n"
            "max_items = %d\n"
            "max_depth = %d\n"
            "include_binary = %s\n"
            "section = ResMgr.root if not resource_path else ResMgr.openSection(resource_path)\n"
            "if section is None: raise IOError('Resource not found: ' + resource_path)\n"
            "budget = [max_items]\n"
            "value_names = ('asString', 'asWideString', 'asInt', 'asInt64', "
            "'asFloat', 'asBool', 'asVector2', 'asVector3', 'asVector4', "
            "'asMatrix', 'asBlob')\n"
            "def safe_value(value):\n"
            "    if isinstance(value, (str, unicode)):\n"
            "        return value[:4000]\n"
            "    try:\n"
            "        if isinstance(value, (int, long, float, bool)) or value is None:\n"
            "            return value\n"
            "    except NameError: pass\n"
            "    return repr(value)[:1000]\n"
            "def inspect_node(node, node_path, depth):\n"
            "    result = {'path': node_path, 'type': type(node).__name__, "
            "'depth': depth, 'name': None, 'child_count': 0, "
            "'children': [], 'values': {}, 'errors': {}}\n"
            "    try: result['name'] = getattr(node, 'name')\n"
            "    except Exception as exc: result['errors']['name'] = repr(exc)\n"
            "    try: count = len(node)\n"
            "    except Exception as exc:\n"
            "        count = 0\n"
            "        result['errors']['length'] = repr(exc)\n"
            "    result['child_count'] = count\n"
            "    try: result['keys'] = list(node.keys())[:max_items]\n"
            "    except Exception as exc: result['errors']['keys'] = repr(exc)\n"
            "    for attr in value_names:\n"
            "        try:\n"
            "            value = getattr(node, attr)\n"
            "            if callable(value): continue\n"
            "            result['values'][attr] = safe_value(value)\n"
            "        except Exception as exc:\n"
            "            result['errors'][attr] = repr(exc)\n"
            "    if include_binary:\n"
            "        for attr in ('asBinary', 'asBlob'):\n"
            "            try:\n"
            "                raw = getattr(node, attr)\n"
            "                if callable(raw): continue\n"
            "                if isinstance(raw, (str, unicode)):\n"
            "                    raw_bytes = raw.encode('utf-8') if isinstance(raw, unicode) else raw\n"
            "                    result[attr + '_binary'] = {'length': len(raw_bytes), "
            "'sha1': hashlib.sha1(raw_bytes).hexdigest(), "
            "'preview_base64': base64.b64encode(raw_bytes[:192])}\n"
            "            except Exception as exc:\n"
            "                result['errors'][attr + '_binary'] = repr(exc)\n"
            "    if depth >= max_depth or budget[0] <= 0:\n"
            "        if count: result['children_truncated'] = True\n"
            "        return result\n"
            "    processed_children = 0\n"
            "    while processed_children < count and budget[0] > 0:\n"
            "        index = processed_children\n"
            "        processed_children += 1\n"
            "        budget[0] -= 1\n"
            "        try:\n"
            "            child_name = node.childName(index)\n"
            "        except Exception:\n"
            "            try: child_name = result.get('keys', [])[index]\n"
            "            except Exception: child_name = '<child_%d>' % index\n"
            "        try: child = node.child(index)\n"
            "        except Exception as exc:\n"
            "            result['children'].append({'index': index, 'name': child_name, "
            "'error': repr(exc)})\n"
            "            continue\n"
            "        if child is None:\n"
            "            result['children'].append({'index': index, 'name': child_name, "
            "'error': 'child() returned None'})\n"
            "            continue\n"
            "        child_path = node_path + '/' + str(child_name)\n"
            "        result['children'].append({'index': index, 'name': child_name, "
            "'node': inspect_node(child, child_path, depth + 1)})\n"
            "    if processed_children < count: result['children_truncated'] = True\n"
            "    return result\n"
            "data = inspect_node(section, resource_path or '/', 0)\n"
            "_wot_result['data'] = {'resource_path': resource_path, "
            "'backend': 'ResMgr DataSection API (concrete native backend may be PackedSection)', "
            "'max_items': max_items, 'max_depth': max_depth, "
            "'remaining_node_budget': budget[0], 'tree': data}\n"
            % (path, max_items, max_depth,
               "True" if include_binary else "False")
        )
        return self._probe(body)
    def scan_module_probe(self, module_name, import_if_needed=False):
        """Import exactly one module when requested, then inventory its namespace."""
        name = self.validate_name(module_name)
        body = (
            "import sys, importlib, inspect, types, traceback\n"
            "name = %r\n"
            "before = set(sys.modules.keys())\n"
            "was_loaded = name in sys.modules\n"
            "result = {'name': name, 'was_loaded': was_loaded, "
            "'import_attempted': bool(%s), 'imported_now': False, "
            "'import_ok': False, 'members': [], "
            "'import_side_effects_possible': True, "
            "'bigworld_pyc_write_possible': True}\n"
            "try:\n"
            "    if was_loaded:\n"
            "        module = sys.modules.get(name)\n"
            "    elif %s:\n"
            "        importer = getattr(importlib, 'import_module', None)\n"
            "        if importer is not None:\n"
            "            module = importer(name)\n"
            "        else:\n"
            "            module = __import__(name, globals(), locals(), ['*'])\n"
            "        result['imported_now'] = True\n"
            "    else:\n"
            "        raise ImportError('Module is not loaded; import_if_needed is false')\n"
            "    namespace = getattr(module, '__dict__', {})\n"
            "    result.update({'import_ok': True, 'file': namespace.get('__file__'), "
            "'package': namespace.get('__package__'), "
            "'path': list(namespace.get('__path__', [])) "
            "if namespace.get('__path__') is not None else None, "
            "'loader': repr(namespace.get('__loader__'))[:500], "
            "'doc': (namespace.get('__doc__') or '')[:2000], "
            "'member_total': len(namespace)})\n"
            "    limit = 12000\n"
            "    for key in sorted(namespace.keys())[:limit]:\n"
            "        value = namespace[key]\n"
            "        value_type = type(value)\n"
            "        kind = 'data'\n"
            "        try:\n"
            "            if inspect.ismodule(value): kind = 'module'\n"
            "            elif inspect.isclass(value): kind = 'class'\n"
            "            elif inspect.isfunction(value): kind = 'function'\n"
            "            elif inspect.ismethod(value): kind = 'method'\n"
            "            elif inspect.isbuiltin(value): kind = 'builtin'\n"
            "            elif callable(value): kind = 'callable'\n"
            "        except Exception: pass\n"
            "        try: object_name = getattr(value, '__name__', None)\n"
            "        except Exception: object_name = None\n"
            "        try: object_module = getattr(value, '__module__', None)\n"
            "        except Exception: object_module = None\n"
            "        try: doc = getattr(value, '__doc__', None)\n"
            "        except Exception: doc = None\n"
            "        result['members'].append({'name': key, 'kind': kind, "
            "'type': value_type.__name__, "
            "'type_module': getattr(value_type, '__module__', None), "
            "'object_name': object_name, 'object_module': object_module, "
            "'callable': callable(value), 'doc': doc[:1000] if isinstance(doc, basestring) else None})\n"
            "    result['members_truncated'] = len(namespace) > limit\n"
            "except BaseException as exc:\n"
            "    result['import_error'] = repr(exc)\n"
            "    result['traceback'] = traceback.format_exc()\n"
            "    result['import_ok'] = False\n"
            "result['newly_loaded_modules'] = sorted(list(set(sys.modules.keys()) - before))\n"
            "_wot_result['data'] = result\n"
            % (name, "True" if import_if_needed else "False",
               "True" if import_if_needed else "False")
        )
        return self._probe(body)

    def packed_section_discovery_probe(self):
        """Discover the ResMgr DataSection interface and resource roots."""
        return self._probe(
            "import sys\n"
            "ResMgr = sys.modules.get('ResMgr')\n"
            "if ResMgr is None: raise ImportError('ResMgr is not loaded')\n"
            "root = getattr(ResMgr, 'root', None)\n"
            "root_info = {'available': root is not None}\n"
            "if root is not None:\n"
            "    root_info['type'] = type(root).__name__\n"
            "    try: root_info['child_count'] = len(root)\n"
            "    except Exception as exc: root_info['child_count_error'] = repr(exc)\n"
            "    try: root_info['keys'] = list(root.keys())[:500]\n"
            "    except Exception as exc: root_info['keys_error'] = repr(exc)\n"
            "    try: root_info['api'] = sorted(dir(root))\n"
            "    except Exception: root_info['api'] = []\n"
            "module_api = sorted([x for x in dir(ResMgr) if not x.startswith('_')])\n"
            "paths = []\n"
            "for path in list(sys.path):\n"
            "    try: is_dir = bool(ResMgr.isDir(path))\n"
            "    except Exception: is_dir = False\n"
            "    paths.append({'path': path, 'is_resource_directory': is_dir})\n"
            "_wot_result['data'] = {'resmgr_api': module_api, 'root': root_info, "
            "'resource_paths': paths, "
            "'data_section_python_type': getattr(getattr(ResMgr, 'DataSection', None), "
            "'__name__', None), "
            "'data_section_value_api': ['asString', 'asWideString', 'asInt', 'asInt64', "
            "'asFloat', 'asBool', 'asVector2', 'asVector3', 'asVector4', 'asMatrix', "
            "'asBinary', 'asBlob'], "
            "'data_section_child_api': ['keys', 'items', 'values', 'child', 'childName', "
            "'has_key', 'readString', 'readInt', 'readInt64', 'readFloat', 'readBool', "
            "'readVector2', 'readVector3', 'readVector4', 'readMatrix', 'readBlob', "
            "'readStrings', 'readWideStrings', 'readInts', 'readFloats', "
            "'readVector2s', 'readVector3s', 'readVector4s'], "
            "'packed_backend_note': 'PackedSection is a native DataSection implementation; "
            "the Python wrapper may expose only ResMgr.DataSection, not a separate PackedSection class.'}\n"
        )

    def packed_section_probe(self, resource_path, max_items=1000,
                             max_depth=5, include_binary=False):
        """Read a resource through DataSection; preserve duplicate child keys and typed values."""
        path = resource_path or ""
        if not isinstance(path, str) or len(path) > 2048:
            raise ValueError("Invalid resource path")
        max_items = max(1, min(int(max_items), 10000))
        max_depth = max(0, min(int(max_depth), 20))
        body = (
            "import ResMgr, hashlib, base64, traceback\n"
            "resource_path = %r\n"
            "max_items = %d\n"
            "max_depth = %d\n"
            "include_binary = %s\n"
            "section = ResMgr.root if not resource_path else ResMgr.openSection(resource_path)\n"
            "if section is None: raise IOError('Resource not found: ' + resource_path)\n"
            "budget = [max_items]\n"
            "value_names = ('asString', 'asWideString', 'asInt', 'asInt64', "
            "'asFloat', 'asBool', 'asVector2', 'asVector3', 'asVector4', "
            "'asMatrix', 'asBlob')\n"
            "def safe_value(value):\n"
            "    if isinstance(value, (str, unicode)):\n"
            "        return value[:4000]\n"
            "    try:\n"
            "        if isinstance(value, (int, long, float, bool)) or value is None:\n"
            "            return value\n"
            "    except NameError: pass\n"
            "    return repr(value)[:1000]\n"
            "def inspect_node(node, node_path, depth):\n"
            "    result = {'path': node_path, 'type': type(node).__name__, "
            "'depth': depth, 'name': None, 'child_count': 0, "
            "'children': [], 'values': {}, 'errors': {}}\n"
            "    try: result['name'] = getattr(node, 'name')\n"
            "    except Exception as exc: result['errors']['name'] = repr(exc)\n"
            "    try: count = len(node)\n"
            "    except Exception as exc:\n"
            "        count = 0\n"
            "        result['errors']['length'] = repr(exc)\n"
            "    result['child_count'] = count\n"
            "    try: result['keys'] = list(node.keys())[:max_items]\n"
            "    except Exception as exc: result['errors']['keys'] = repr(exc)\n"
            "    for attr in value_names:\n"
            "        try:\n"
            "            value = getattr(node, attr)\n"
            "            if callable(value): continue\n"
            "            result['values'][attr] = safe_value(value)\n"
            "        except Exception as exc:\n"
            "            result['errors'][attr] = repr(exc)\n"
            "    if include_binary:\n"
            "        for attr in ('asBinary', 'asBlob'):\n"
            "            try:\n"
            "                raw = getattr(node, attr)\n"
            "                if callable(raw): continue\n"
            "                if isinstance(raw, (str, unicode)):\n"
            "                    raw_bytes = raw.encode('utf-8') if isinstance(raw, unicode) else raw\n"
            "                    result[attr + '_binary'] = {'length': len(raw_bytes), "
            "'sha1': hashlib.sha1(raw_bytes).hexdigest(), "
            "'preview_base64': base64.b64encode(raw_bytes[:192])}\n"
            "            except Exception as exc:\n"
            "                result['errors'][attr + '_binary'] = repr(exc)\n"
            "    if depth >= max_depth or budget[0] <= 0:\n"
            "        if count: result['children_truncated'] = True\n"
            "        return result\n"
            "    processed_children = 0\n"
            "    while processed_children < count and budget[0] > 0:\n"
            "        index = processed_children\n"
            "        processed_children += 1\n"
            "        budget[0] -= 1\n"
            "        try:\n"
            "            child_name = node.childName(index)\n"
            "        except Exception:\n"
            "            try: child_name = result.get('keys', [])[index]\n"
            "            except Exception: child_name = '<child_%d>' % index\n"
            "        try: child = node.child(index)\n"
            "        except Exception as exc:\n"
            "            result['children'].append({'index': index, 'name': child_name, "
            "'error': repr(exc)})\n"
            "            continue\n"
            "        if child is None:\n"
            "            result['children'].append({'index': index, 'name': child_name, "
            "'error': 'child() returned None'})\n"
            "            continue\n"
            "        child_path = node_path + '/' + str(child_name)\n"
            "        result['children'].append({'index': index, 'name': child_name, "
            "'node': inspect_node(child, child_path, depth + 1)})\n"
            "    if processed_children < count: result['children_truncated'] = True\n"
            "    return result\n"
            "data = inspect_node(section, resource_path or '/', 0)\n"
            "_wot_result['data'] = {'resource_path': resource_path, "
            "'backend': 'ResMgr DataSection API (concrete native backend may be PackedSection)', "
            "'max_items': max_items, 'max_depth': max_depth, "
            "'remaining_node_budget': budget[0], 'tree': data}\n"
            % (path, max_items, max_depth,
               "True" if include_binary else "False")
        )
        return self._probe(body)
