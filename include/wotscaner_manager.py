"""Sequential REPL research coordinator."""
from .wotscaner_manager_tool import REPLTools
from .wotdata_manager_tool import LEVELS
class WoTScannerManager:
 def __init__(self,data_manager,repl_tools=None,logger=None):
  self.data=data_manager; self.repl=repl_tools or REPLTools(); self.logger=logger; self.level_index=0
 def set_transport(self,transport): self.repl.attach(transport)
 def capture_loaded_modules(self): return self.repl.execute(self.repl.loaded_modules_probe())
 def import_one(self,module_name): return self.repl.execute(self.repl.import_probe(module_name))
 def active_level(self): return LEVELS[self.level_index] if self.level_index<len(LEVELS) else None
 def complete_level(self,level,validated):
  if level!=self.active_level() or not validated: raise RuntimeError("Level must be validated and completed in order")
  self.level_index+=1
  return self.active_level()
