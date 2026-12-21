"""Serialized REPL helpers. No local source inspection."""
import threading
class REPLTools:
 def __init__(self,transport=None): self.transport=transport; self.lock=threading.RLock()
 def attach(self,transport): self.transport=transport
 def execute(self,code):
  if self.transport is None: raise RuntimeError("REPL transport is not configured")
  with self.lock: return self.transport.execute(code)
 def loaded_modules_probe(self): return "import sys\nprint('WOT_REPL_LOADED_MODULES:'+repr(sorted(sys.modules.keys())))"
 def import_probe(self,name):
  if not name or not all(c.isalnum() or c in "._" for c in name): raise ValueError("Invalid module name")
  return "try:\n __import__("+repr(name)+")\n print('WOT_IMPORT_OK:"+name+"')\nexcept Exception as e:\n print('WOT_IMPORT_ERROR:"+name+":'+repr(e))"
