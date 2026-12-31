"""Comprehensive, serialized WoT REPL research tools.

This module runs in the Python 3.11 host. Every generated probe is deliberately
written in Python 2.7-compatible syntax for the in-game client.
"""
import json
import re
import threading
import time
import uuid
from .repl_deep_probes import module_import_context_probe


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

    def __init__(self, transport=None, logger=None, max_output_chars=8000000):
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
        if not isinstance(body, str):
            raise TypeError("Probe body must be source text")
        # The in-game REPL accepts one physical command reliably.  Keep the
        # complete probe in a string and execute it through one-line exec().
        # This avoids interactive-console continuation handling for compound
        # statements (try/for/def) while preserving Python 2.7 compatibility.
        script = (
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
        return "exec(%r)" % script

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
        # Public probe builders already return the complete one-line exec()
        # command.  Raw source bodies (for example capabilities_probe) still
        # need wrapping here.  Do not wrap a generated command a second time:
        # doing so nests an exec() inside the outer try block and can produce
        # invalid "exec(...)except" syntax when the command has no final LF.
        if isinstance(body, str) and body.lstrip().startswith("exec("):
            command = body
        else:
            command = self._probe(body, token)
        started = time.time()
        output = self.execute(command)
        elapsed = time.time() - started
        result = self.decode_result(output)
        if isinstance(result, dict):
            result["_repl_metrics"] = {
                "duration_seconds": round(elapsed, 3),
                "response_chars": len(output),
            }
        return result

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
            "if not x.startswith('_')])\n"
            "data['builtins_count'] = len(data['builtins'])\n"
            "_wot_result['data'] = data\n"
        )
        return self.run_probe(body)

    def loaded_modules_probe(self):
        return self._probe(
            "import sys\n"
            "items = []\n"
            "for name in sorted(sys.modules.keys()):\n"
            "    mod = sys.modules.get(name)\n"
            "    if mod is None: continue\n"
            "    namespace = getattr(mod, '__dict__', {})\n"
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
            "import sys, types\n"
            "module = sys.modules.get(%r)\n"
            "if module is None: raise LookupError('Module is not already loaded')\n"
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
            "import sys, inspect\n"
            "parts = %r.split('.')\n"
            "obj = sys.modules.get(parts[0])\n"
            "if obj is None: raise LookupError('Top-level module is not already loaded')\n"
            "for part in parts[1:]:\n"
            "    _ns = getattr(obj, '__dict__', {})\n"
            "    if part in _ns:\n"
            "        obj = _ns[part]\n"
            "    elif isinstance(obj, type):\n"
            "        for _base in getattr(obj, '__mro__', ()):\n"
            "            if part in getattr(_base, '__dict__', {}):\n"
            "                obj = _base.__dict__[part]\n"
            "                break\n"
            "        else:\n"
            "            raise LookupError(\n"
            "                'Member not found without descriptor evaluation: ' + part)\n"
            "    else:\n"
            "        raise LookupError('Member not found in direct namespace: ' + part)\n"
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
            "import sys, inspect\n"
            "parts = %r.split('.')\n"
            "obj = sys.modules.get(parts[0])\n"
            "if obj is None: raise LookupError('Top-level module is not already loaded')\n"
            "for part in parts[1:]:\n"
            "    _ns = getattr(obj, '__dict__', {})\n"
            "    if part in _ns:\n"
            "        obj = _ns[part]\n"
            "    elif isinstance(obj, type):\n"
            "        for _base in getattr(obj, '__mro__', ()):\n"
            "            if part in getattr(_base, '__dict__', {}):\n"
            "                obj = _base.__dict__[part]\n"
            "                break\n"
            "        else:\n"
            "            raise LookupError(\n"
            "                'Member not found without descriptor evaluation: ' + part)\n"
            "    else:\n"
            "        raise LookupError('Member not found in direct namespace: ' + part)\n"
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
            "import sys, inspect, types\n"
            "parts = %r.split('.')\n"
            "obj = sys.modules.get(parts[0])\n"
            "if obj is None: raise LookupError('Top-level module is not already loaded')\n"
            "for part in parts[1:]:\n"
            "    _ns = getattr(obj, '__dict__', {})\n"
            "    if part in _ns:\n"
            "        obj = _ns[part]\n"
            "    elif isinstance(obj, type):\n"
            "        for _base in getattr(obj, '__mro__', ()):\n"
            "            if part in getattr(_base, '__dict__', {}):\n"
            "                obj = _base.__dict__[part]\n"
            "                break\n"
            "        else:\n"
            "            raise LookupError(\n"
            "                'Member not found without descriptor evaluation: ' + part)\n"
            "    else:\n"
            "        raise LookupError('Member not found in direct namespace: ' + part)\n"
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
            "import sys, inspect\n"
            "parts = %r.split('.')\n"
            "obj = sys.modules.get(parts[0])\n"
            "if obj is None: raise LookupError('Top-level module is not already loaded')\n"
            "for part in parts[1:]:\n"
            "    _ns = getattr(obj, '__dict__', {})\n"
            "    if part in _ns:\n"
            "        obj = _ns[part]\n"
            "    elif isinstance(obj, type):\n"
            "        for _base in getattr(obj, '__mro__', ()):\n"
            "            if part in getattr(_base, '__dict__', {}):\n"
            "                obj = _base.__dict__[part]\n"
            "                break\n"
            "        else:\n"
            "            raise LookupError(\n"
            "                'Member not found without descriptor evaluation: ' + part)\n"
            "    else:\n"
            "        raise LookupError('Member not found in direct namespace: ' + part)\n"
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
            "import sys, pkgutil\n"
            "pkg = sys.modules.get(%r)\n"
            "if pkg is None:\n"
            "    raise LookupError('Package is not already loaded; use IMPORT_ONE first')\n"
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
            "import sys\n"
            "mod = sys.modules.get(%r)\n"
            "if mod is None: raise LookupError('Module is not already loaded')\n"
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
            return self.descriptor_probe(target)
        if level == LEVEL_NAMES[6]:
            return self.object_probe(target, False)
        return self.function_detail_probe(
            target, bool(options.get("include_bytecode", True)))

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

    def native_module_probe(self, module_name):
        from .repl_deep_probes import native_module_probe
        return self._probe(native_module_probe(self.validate_name(module_name)))

    def descriptor_probe(self, qualified_name):
        from .repl_deep_probes import descriptor_probe
        return self._probe(descriptor_probe(self.validate_name(qualified_name)))

    def function_detail_probe(self, qualified_name, include_bytecode=True):
        from .repl_deep_probes import function_detail_probe
        return self._probe(function_detail_probe(
            self.validate_name(qualified_name), bool(include_bytecode)))

    def resource_directory_probe(self, directory="", offset=0, limit=200):
        from .repl_deep_probes import resource_directory_probe
        return self._probe(resource_directory_probe(directory, offset, limit))

    def loaded_module_names_probe(self):
        from .repl_deep_probes import loaded_module_names_probe
        return self._probe(loaded_module_names_probe())

    def loaded_module_page_probe(self, offset=0, limit=300):
        from .repl_deep_probes import loaded_module_page_probe
        return self._probe(loaded_module_page_probe(offset, limit))

    def import_system_probe(self, max_cache=500, offset=0):
        from .repl_deep_probes import import_system_probe
        return self._probe(import_system_probe(max_cache, offset))

    def runtime_health_probe(self):
        from .repl_deep_probes import runtime_health_probe
        return self._probe(runtime_health_probe())

    def engine_api_probe(self):
        from .repl_deep_probes import engine_api_probe
        return self._probe(engine_api_probe())

    def resource_api_probe(self):
        from .repl_deep_probes import resource_api_probe
        return self._probe(resource_api_probe())

    def engine_type_probe(self, module_names=None, max_classes=300, max_members=300):
        from .repl_deep_probes import engine_type_probe
        return self._probe(engine_type_probe(module_names, max_classes, max_members))

    def engine_registry_probe(self, max_modules=300, max_names=None, offset=0):
        from .repl_deep_probes import engine_registry_probe
        return self._probe(engine_registry_probe(max_modules, max_names, offset))

    def wot_component_probe(
            self, module_names=None, max_modules=40, max_classes=500,
            max_members=400, max_globals=200, max_values=300):
        from .repl_deep_probes import wot_component_probe
        return self._probe(wot_component_probe(
            module_names, max_modules, max_classes, max_members,
            max_globals, max_values))

    def wot_runtime_links_probe(
            self, module_names=None, max_modules=30, max_classes=400,
            max_members=300, max_globals=300, max_items=100):
        from .repl_deep_probes import wot_runtime_links_probe
        return self._probe(wot_runtime_links_probe(
            module_names, max_modules, max_classes, max_members,
            max_globals, max_items))


    def module_import_context_probe(self, module_names, max_source_chars=12000):
        """Inspect source imports for failed modules without importing them."""
        names = [self.validate_name(name) for name in module_names]
        return self._probe(module_import_context_probe(names, max_source_chars))

    def module_namespace_page_probe(self, module_name, offset=0, limit=200):
        from .repl_deep_probes import module_namespace_page_probe
        return self._probe(module_namespace_page_probe(module_name, offset, limit))

    def namespace_page_probe(self, qualified_name, offset=0, limit=200):
        from .repl_deep_probes import namespace_page_probe
        return self._probe(namespace_page_probe(qualified_name, offset, limit))

    def wot_component_page_probe(self, module_names, offset=0, limit=5):
        from .repl_deep_probes import wot_component_page_probe
        return self._probe(wot_component_page_probe(module_names, offset, limit))

    def wot_runtime_links_page_probe(self, module_names, offset=0, limit=5):
        from .repl_deep_probes import wot_runtime_links_page_probe
        return self._probe(wot_runtime_links_page_probe(module_names, offset, limit))

    def wot_combined_page_probe(self, module_names, offset=0, limit=20):
        from .repl_deep_probes import wot_combined_page_probe
        return self._probe(wot_combined_page_probe(module_names, offset, limit))

    def global_container_page_probe(
            self, module_name, global_name, offset=0, limit=100):
        from .repl_deep_probes import global_container_page_probe
        return self._probe(global_container_page_probe(
            module_name, global_name, offset, limit))

    def class_member_page_probe(self, qualified_name, offset=0, limit=100):
        from .repl_deep_probes import class_member_page_probe
        return self._probe(class_member_page_probe(
            qualified_name, offset, limit))

    def deep_targets_page_probe(self, targets, limit=200, max_targets=4):
        from .repl_deep_probes import deep_targets_page_probe
        return self._probe(
            deep_targets_page_probe(targets, limit, max_targets=max_targets))

    def native_interface_candidates_probe(self):
        from .repl_deep_probes import native_interface_candidates_probe
        return self._probe(native_interface_candidates_probe())

    def runtime_objects_probe(self, module_names=None, max_modules=40,
                              max_objects=1000):
        """Summarize existing module-global objects without invoking them."""
        names = module_names or [
            "BigWorld", "Avatar", "PlayerAvatar", "ScriptComponent",
            "DynamicScriptComponent", "Event", "PlayerEvents",
            "Vehicle", "VehicleAppearance", "component_loading",
        ]
        return self._probe(
            "import sys, types\n"
            "requested = %r\n"
            "max_modules = max(1, int(%r))\n"
            "max_objects = max(1, int(%r))\n"
            "selected = [name for name in requested if name in sys.modules]"
            "[:max_modules]\n"
            "objects = []\n"
            "scanned_modules = []\n"
            "truncated = False\n"
            "for module_name in selected:\n"
            "    module = sys.modules.get(module_name)\n"
            "    namespace = getattr(module, '__dict__', {}) if module is not None else {}\n"
            "    scanned_modules.append(module_name)\n"
            "    for name in sorted(namespace.keys()):\n"
            "        value = namespace.get(name)\n"
            "        value_type = type(value)\n"
            "        type_name = getattr(value_type, '__name__', 'unknown')\n"
            "        if value_type in (types.ModuleType, types.FunctionType, "
            "types.BuiltinFunctionType, type):\n"
            "            continue\n"
            "        if type_name in ('classobj', 'instancemethod', "
            "'unboundmethod', 'code'):\n"
            "            continue\n"
            "        item = {'module': module_name, 'name': name, "
            "'type': type_name, 'type_module': getattr(value_type, '__module__', None), "
            "'identity': id(value)}\n"
            "        if value_type in (list, tuple, dict, set, frozenset):\n"
            "            item['size'] = len(value)\n"
            "            if value_type is dict:\n"
            "                item['key_types'] = sorted(set("
            "[type(key).__name__ for key in list(value.keys())[:20]]))\n"
            "            else:\n"
            "                item['item_types'] = sorted(set("
            "[type(entry).__name__ for entry in list(value)[:20]]))\n"
            "        elif value_type in (type(None), bool, int, long, float, str, unicode):\n"
            "            item['value'] = repr(value)[:300]\n"
            "        objects.append(item)\n"
            "        if len(objects) >= max_objects:\n"
            "            truncated = True\n"
            "            break\n"
            "    if truncated: break\n"
            "_wot_result['data'] = {'modules': scanned_modules, "
            "'objects': objects, 'object_count': len(objects), "
            "'truncated': truncated, 'module_limit': max_modules, "
            "'object_limit': max_objects}\n"
            % (names, max_modules, max_objects)
        )

    def implementation_inventory_probe(self, module_names=None,
                                       max_modules=100, max_functions=3000):
        """Inventory loaded Python function code objects without calling them."""
        names = module_names or []
        return self._probe(
            "import sys, types\n"
            "requested = %r\n"
            "max_modules = max(1, int(%r))\n"
            "max_functions = max(1, int(%r))\n"
            "all_names = sorted(sys.modules.keys())\n"
            "if requested:\n"
            "    module_names = requested\n"
            "else:\n"
            "    preferred_prefixes = ('Avatar', 'BigWorld', 'Player', "
            "'ScriptComponent', 'DynamicScriptComponent', 'Event', 'gui', "
            "'vehicle_systems', 'battleground', 'common', 'items')\n"
            "    preferred = [name for name in all_names "
            "if name.startswith(preferred_prefixes)]\n"
            "    others = [name for name in all_names if name not in preferred]\n"
            "    module_names = preferred + others\n"
            "module_names = module_names[:max_modules]\n"
            "functions = []\n"
            "seen = set()\n"
            "truncated = False\n"
            "def add_function(qualified_name, value):\n"
            "    global truncated\n"
            "    func = None\n"
            "    if type(value) is types.FunctionType: func = value\n"
            "    elif type(value) is types.MethodType: func = value.im_func\n"
            "    elif hasattr(types, 'UnboundMethodType') and "
            "type(value) is types.UnboundMethodType: func = value.im_func\n"
            "    if func is None: return\n"
            "    code = getattr(func, 'func_code', None)\n"
            "    if code is None or qualified_name in seen: return\n"
            "    seen.add(qualified_name)\n"
            "    functions.append({'name': qualified_name, "
            "'module': getattr(func, '__module__', None), "
            "'code_name': code.co_name, 'filename': code.co_filename, "
            "'firstlineno': code.co_firstlineno, 'argcount': code.co_argcount, "
            "'varnames': list(code.co_varnames[:50]), "
            "'names': list(code.co_names[:120]), "
            "'constants': [repr(item)[:160] for item in code.co_consts[:40]], "
            "'nested_code': [item.co_name for item in code.co_consts "
            "if type(item) is types.CodeType], "
            "'freevars': list(code.co_freevars), "
            "'cellvars': list(code.co_cellvars), "
            "'bytecode_repr': repr(code.co_code)[:1200], "
            "'flags': code.co_flags})\n"
            "for module_name in module_names:\n"
            "    module = sys.modules.get(module_name)\n"
            "    namespace = getattr(module, '__dict__', {}) if module is not None else {}\n"
            "    for name, value in namespace.items():\n"
            "        add_function(module_name + '.' + str(name), value)\n"
            "        if type(value) in (type, getattr(types, 'ClassType', type)):\n"
            "            class_ns = getattr(value, '__dict__', {})\n"
            "            for member_name, member in class_ns.items():\n"
            "                add_function(module_name + '.' + str(name) + '.' + "
            "str(member_name), member)\n"
            "                if len(functions) >= max_functions:\n"
            "                    truncated = True\n"
            "                    break\n"
            "        if len(functions) >= max_functions:\n"
            "            truncated = True\n"
            "            break\n"
            "    if truncated: break\n"
            "_wot_result['data'] = {'modules_scanned': len(module_names), "
            "'module_names': module_names, 'functions': functions, "
            "'function_count': len(functions), "
            "'truncated': truncated, 'module_limit': max_modules, "
            "'function_limit': max_functions}\n"
            % (names, max_modules, max_functions)
        )

    def module_inventory_probe(self):
        """Inventory loaded modules and discover modules in Python and BigWorld resource paths."""
        return self._probe(
            "import sys, pkgutil, os, traceback, re\n"
            "loaded = []\n"
            "loaded_names = set(sys.modules.keys())\n"
            "for module_name in sorted(loaded_names):\n"
            "    module = sys.modules.get(module_name)\n"
            "    namespace = getattr(module, '__dict__', {}) if module is not None else {}\n"
            "    # Level 4 only needs stable names here. Per-module metadata is collected\n"
            "    # by scan_module_probe, keeping this discovery response compact.\n"
            "    loaded.append({'name': module_name})\n"
            "candidates = {}\n"
            "def add_candidate(name, is_package, origin, kind, importable=True):\n"
            "    if not name: return\n"
            "    if any(not re.match(r'^[A-Za-z_][A-Za-z0-9_]*$', part)\n"
            "           for part in name.split('.')): return\n"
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
            "    if ResMgr is None:\n"
            "        raise ImportError('ResMgr is not loaded; discovery will not bootstrap it')\n"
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
            "                    if entry not in roots and ResMgr.isDir(entry):\n"
            "                        roots.append(entry)\n"
            "            except Exception: pass\n"
            "    resource_report['roots'] = list(roots)\n"
            "    visited = set()\n"
            "    # Bound the single REPL response. Further candidates are discovered by\n"
            "    # pkgutil; the ResMgr walk is a supplementary source, not a dump.\n"
            "    max_directories = 250\n"
            "    max_files = 2500\n"
            "    max_depth = 24\n"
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
            "                resource_report['errors'].append(\n"
            "                    {'path': current_path, 'error': repr(exc)})\n"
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
            "                child_relative = (relative + '/' + child_name\n"
            "                                  if relative else child_name)\n"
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
            "            full_name = (active_prefix + '.' + short_name\n"
            "                         if active_prefix else short_name)\n"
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
            "'meta_path': [repr(x)[:160] for x in sys.meta_path], "
            "'path_hooks': [repr(x)[:160] for x in sys.path_hooks]}\n"
        )

    def scan_module_probe(self, module_name, import_if_needed=False):
        """Import exactly one module when requested, then inventory its namespace."""
        name = self.validate_name(module_name)
        body = (
            "import sys, importlib, inspect, types, traceback\n"
            "name = %r\n"
            "before = set(sys.modules.keys())\n"
            "sys_modules_entry_present = name in sys.modules\n"
            "sys_modules_entry_is_none = sys_modules_entry_present and sys.modules.get(name) is None\n"
            "was_loaded = sys_modules_entry_present and not sys_modules_entry_is_none\n"
            "result = {'name': name, 'was_loaded': was_loaded, "
            "'sys_modules_entry_present': sys_modules_entry_present, "
            "'sys_modules_entry_is_none': sys_modules_entry_is_none, "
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
            "    # Keep one module response bounded; classes and members are\n"
            "    # expanded by Levels 5 and 6 using dedicated paged probes.\n"
            "    keys = list(namespace.keys())\n"
            "    keys.sort(key=lambda key: repr(key))\n"
            "    limit = 3000\n"
            "    for key in keys[:limit]:\n"
            "        try:\n"
            "            value = namespace[key]\n"
            "            value_type = type(value)\n"
            "            kind = 'data'\n"
            "            if value_type is types.ModuleType: kind = 'module'\n"
            "            elif value_type is types.FunctionType: kind = 'function'\n"
            "            elif value_type is types.MethodType: kind = 'method'\n"
            "            elif value_type is types.BuiltinFunctionType: kind = 'builtin'\n"
            "            elif isinstance(value, (type, getattr(types, 'ClassType', type))):\n"
            "                kind = 'class'\n"
            "            elif callable(value): kind = 'callable'\n"
            "            result['members'].append({'name': str(key), 'kind': kind,\n"
            "                'type': value_type.__name__,\n"
            "                'type_module': getattr(value_type, '__module__', None),\n"
            "                'callable': callable(value)})\n"
            "        except BaseException as member_exc:\n"
            "            result['members'].append({'name': repr(key)[:200],\n"
            "                'kind': 'unreadable', 'error': repr(member_exc)[:500]})\n"
            "    result['members_truncated'] = len(keys) > limit\n"
            "except BaseException as exc:\n"
            "    result['import_error'] = repr(exc)\n"
            "    result['traceback'] = traceback.format_exc()\n"
            "    result['import_ok'] = False\n"
            "result['newly_loaded_modules'] = sorted([module_name for module_name in set(sys.modules.keys()) - before if sys.modules.get(module_name) is not None])\n"
            "_wot_result['data'] = result\n"
            % (name, "True" if import_if_needed else "False",
               "True" if import_if_needed else "False",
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
            "'packed_backend_note': ('PackedSection is a native DataSection implementation; "
            "the Python wrapper may expose only ResMgr.DataSection, not a separate "
            "PackedSection class.')}\n"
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
            "                    raw_bytes = (raw.encode('utf-8')\n"
            "                                 if isinstance(raw, unicode) else raw)\n"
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
