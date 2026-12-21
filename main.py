"""WoT API Scanner: clean GUI entry point."""
import json, logging
from pathlib import Path
import tkinter as tk
from tkinter import ttk
from include.wotdata_manager import WOTDataManager
from include.wotscaner_manager import WoTScannerManager
BASE=Path(__file__).resolve().parent
def bootstrap():
 config=json.loads((BASE/"main_config.json").read_text(encoding="utf-8"))
 for folder in ("include","old","log","wotdata"): (BASE/folder).mkdir(exist_ok=True)
 log_file=BASE/"log"/"log.txt"
 if not log_file.exists(): log_file.touch()
 logger=logging.getLogger("wotapi"); logger.setLevel(logging.DEBUG)
 if not logger.handlers:
  h=logging.FileHandler(str(log_file),encoding="utf-8")
  h.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s")); logger.addHandler(h)
 data=WOTDataManager(BASE/config["paths"]["wotdata"],logger); data.initialize()
 logger.info("Application initialized; AI and local source research are disabled")
 return config,logger,data
class App:
 def __init__(self,root,config,logger,data):
  self.root=root; self.logger=logger; self.data=data; self.scanner=WoTScannerManager(data,logger=logger)
  root.title(config["app"]["name"]); root.geometry("1100x720")
  self.status=tk.StringVar(value="WOTDATA ready; REPL transport not connected")
  bar=ttk.Frame(root,padding=8); bar.pack(fill="x")
  ttk.Label(bar,text="WoT API Scanner",font=("Segoe UI",16,"bold")).pack(anchor="w")
  levels=ttk.Frame(bar); levels.pack(fill="x",pady=6)
  for level in config["levels"]: ttk.Button(levels,text="Scan "+level,command=lambda x=level:self.scan_request(x)).pack(side="left",padx=2)
  ttk.Button(bar,text="Load WOT DATA",command=self.load_data).pack(anchor="w")
  panes=ttk.Panedwindow(root,orient="horizontal"); panes.pack(fill="both",expand=True,padx=8,pady=8)
  self.tree=ttk.Treeview(panes); self.details=tk.Text(panes,wrap="word"); self.description=tk.Text(panes,wrap="word")
  panes.add(self.tree,weight=1); panes.add(self.details,weight=2); panes.add(self.description,weight=2)
  self.tree.bind("<<TreeviewSelect>>",self.select)
  ttk.Label(root,textvariable=self.status,anchor="w",relief="sunken").pack(fill="x",side="bottom")
 def scan_request(self,level):
  self.status.set("REPL transport required: "+level); self.logger.info("Scan requested for %s; no transport configured",level)
 def load_data(self):
  self.tree.delete(*self.tree.get_children())
  for level,count in self.data.counts().items(): self.tree.insert("","end",text="%s (%d)"%(level,count),values=(level,))
  self.status.set("WOTDATA level summary loaded")
 def select(self,event=None):
  item=self.tree.selection()
  if not item:return
  level=self.tree.item(item[0],"values")[0]
  self.details.delete("1.0","end"); self.details.insert("end","Level: "+level+"\nRecord details will appear here when records are selected.")
  self.description.delete("1.0","end")
def main():
 config,logger,data=bootstrap(); root=tk.Tk(); App(root,config,logger,data); root.mainloop()
if __name__=="__main__": main()
