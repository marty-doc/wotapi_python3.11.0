"""Serialized REPL helpers; no local source inspection is performed."""

import threading


class REPLTools:
    """Serialize all commands sent through the configured transport."""

    def __init__(self, transport=None):
        self.transport = transport
        self.lock = threading.RLock()

    def attach(self, transport):
        """Set the active transport; None detaches it."""
        self.transport = transport

    def execute(self, code):
        """Execute one source string through the active REPL transport."""
        if self.transport is None:
            raise RuntimeError("REPL transport is not configured")

        with self.lock:
            return self.transport.execute(code)

    @staticmethod
    def loaded_modules_probe():
        """Return a Python 2.7-compatible loaded-module inventory probe."""
        return (
            "import sys\n"
            "print('WOT_REPL_LOADED_MODULES:' + "
            "repr(sorted(sys.modules.keys())))"
        )

    @staticmethod
    def import_probe(name):
        """Build a safe import probe for one dotted module name."""
        if not isinstance(name, str) or not name:
            raise ValueError("Invalid module name")

        parts = name.split(".")
        if any(not part.isidentifier() for part in parts):
            raise ValueError("Invalid module name")

        return (
            "try:\n"
            "    __import__(%r)\n" % name
            + "    print('WOT_IMPORT_OK:%s')\n" % name
            + "except Exception as exc:\n"
            + "    print('WOT_IMPORT_ERROR:%s:' + repr(exc))\n" % name
        )
