"""Public WOTDATA manager."""
from .wotdata_manager_tool import WOTDataTools
class WOTDataManager:
 def __init__(self,root,logger=None): self.tools=WOTDataTools(root)
 def initialize(self): return self.tools.initialize()
 def counts(self): return self.tools.counts()
 def read_page(self,level,shard="records.jsonl",offset=0,limit=100): return self.tools.read_page(level,shard,offset,limit)
 def append_record(self,level,record,shard="records.jsonl"): return self.tools.append_record(level,record,shard)
