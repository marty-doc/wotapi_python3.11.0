"""WoT API Scanner — main GUI and application bootstrap."""
import json
import logging
import queue
import threading
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path

from include.wotdata_manager import WOTDataManager
from include.wotscaner_manager import WoTScannerManager
from include.repl_tcp_transport import TCPREPLTransport

BASE = Path(__file__).resolve().parent
LEVEL_TITLES = (
    ("lvl1_architecture", "Level 1 — Architecture"),
    ("lvl2_components", "Level 2 — Components"),
    ("lvl3_packages", "Level 3 — Packages"),
    ("lvl4_modules", "Level 4 — Modules"),
    ("lvl5_types", "Level 5 — Types"),
    ("lvl6_members", "Level 6 — Members"),
    ("lvl7_objects", "Level 7 — Runtime objects"),
    ("lvl8_implementation", "Level 8 — Implementation"),
)


def bootstrap():
    config_path = BASE / "main_config.json"
    config = json.loads(config_path.read_text(encoding="utf-8"))
    for folder in ("include", "old", "log", "wotdata"):
        (BASE / folder).mkdir(parents=True, exist_ok=True)

    log_file = BASE / config["paths"].get("log_file", "log/log.txt")
    log_file.parent.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("wotapi")
    logger.setLevel(logging.DEBUG)
    if not logger.handlers:
        handler = logging.FileHandler(str(log_file), encoding="utf-8")
        handler.setFormatter(logging.Formatter(
            "%(asctime)s %(levelname)s [%(name)s] %(message)s"))
        logger.addHandler(handler)

    data = WOTDataManager(BASE / config["paths"]["wotdata"], logger)
    data.initialize()
    logger.info("Application initialized")
    return config, logger, data


class App:
    def __init__(self, root, config, logger, data):
        self.root = root
        self.config = config
        self.logger = logger
        self.data = data
        self.scanner = WoTScannerManager(data, logger=logger)
        self._connect_results = queue.Queue()
        self._connect_worker = None
        self.records = {}
        self.descriptions = {}
        self.selected_record_id = None
        self.description_path = data.tools.root / "descriptions.json"
        self._load_descriptions()

        root.title(config["app"].get("name", "WoT API Scanner"))
        root.geometry("1024x768")
        root.resizable(False, False)
        self._style()
        self._build_layout()
        self._refresh_level_controls()
        self._set_status("Ready. Waiting for the in-game REPL connection.")
        self._update_repl_state()
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("AppTitle.TLabel", font=("Segoe UI", 17, "bold"))
        style.configure("Section.TLabelframe.Label",
                        font=("Segoe UI", 9, "bold"))
        style.configure("Level.TButton", padding=(7, 6))
        style.configure("Status.TLabel", padding=(8, 4))
        style.configure("Treeview", rowheight=25, font=("Segoe UI", 9))
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))

    def _build_layout(self):
        outer = ttk.Frame(self.root, padding=10)
        outer.pack(fill="both", expand=True)

        # Research controls: one button and one independent progress/status bar per level.
        scan_box = ttk.LabelFrame(outer, text="Research levels",
                                 style="Section.TLabelframe", padding=8)
        scan_box.pack(fill="x", pady=(0, 8))
        self.level_buttons = {}
        self.level_progress = {}
        self.level_state = {}
        for level, title in LEVEL_TITLES:
            line = ttk.Frame(scan_box)
            line.pack(fill="x", pady=2)
            button = ttk.Button(
                line, text="Scan " + title, style="Level.TButton",
                command=lambda value=level: self.scan_request(value),
                width=29)
            button.pack(side="left")
            progress = ttk.Progressbar(line, mode="determinate",
                                       maximum=100, length=250)
            progress.pack(side="left", fill="x", expand=True, padx=(10, 8))
            state = tk.StringVar(value="Locked")
            ttk.Label(line, textvariable=state, width=18,
                      anchor="w").pack(side="right")
            self.level_buttons[level] = button
            self.level_progress[level] = progress
            self.level_state[level] = state

        # Compact shared toolbar: WOTDATA action on the left, REPL on the right.
        action_row = ttk.Frame(outer)
        action_row.pack(fill="x", pady=(0, 8))
        self.load_button = ttk.Button(
            action_row, text="Load WOT DATA", command=self.load_data)
        self.load_button.pack(side="left")

        repl_box = ttk.LabelFrame(action_row, text="REPL connection",
                                  style="Section.TLabelframe", padding=(6, 2))
        repl_box.pack(side="right")
        repl_row = ttk.Frame(repl_box)
        repl_row.pack(fill="x")
        self.repl_indicator = tk.Canvas(
            repl_row, width=14, height=14, highlightthickness=0)
        self.repl_indicator.pack(side="left", padx=(1, 4))
        self.repl_dot = self.repl_indicator.create_oval(
            2, 2, 12, 12, fill="#b7791f", outline="")
        self.repl_text = tk.StringVar(value="Not connected")
        ttk.Label(repl_row, textvariable=self.repl_text,
                  font=("Segoe UI", 9, "bold"), width=14,
                  anchor="w").pack(side="left", padx=(0, 6))
        self.connect_button = ttk.Button(
            repl_row, text="Connect", command=self.connect_repl)
        self.connect_button.pack(side="left", padx=2)
        self.disconnect_button = ttk.Button(
            repl_row, text="Disconnect", command=self.disconnect_repl,
            state="disabled")
        self.disconnect_button.pack(side="left", padx=2)
        self.repl_detail = tk.StringVar(
            value="TCP target: 127.0.0.1:2222")
        ttk.Label(repl_row, textvariable=self.repl_detail,
                  foreground="#666", width=42,
                  anchor="w").pack(side="left", padx=(6, 1))

        # Three equal work areas. Shared grid rows keep all viewports aligned.
        work = ttk.Frame(outer)
        work.pack(fill="both", expand=True)
        for column in range(3):
            work.grid_columnconfigure(column, weight=1, uniform="work_panels")
        work.grid_rowconfigure(1, weight=1)

        tree_panel = ttk.Frame(work, padding=(4, 0, 4, 0))
        details_panel = ttk.Frame(work, padding=(4, 0, 4, 0))
        description_panel = ttk.Frame(work, padding=(4, 0, 4, 0))
        for column, panel in enumerate(
                (tree_panel, details_panel, description_panel)):
            panel.grid(row=0, column=column, sticky="nsew")
            panel.grid_columnconfigure(0, weight=1)
            panel.grid_rowconfigure(1, weight=1)
            panel.grid_rowconfigure(2, minsize=24, weight=0)

        ttk.Label(tree_panel, text="WOTDATA",
                  font=("Segoe UI", 10, "bold")).grid(
                      row=0, column=0, sticky="w", pady=(0, 5))
        tree_wrap = ttk.Frame(tree_panel)
        tree_wrap.grid(row=1, column=0, sticky="nsew")
        tree_wrap.grid_rowconfigure(0, weight=1)
        tree_wrap.grid_columnconfigure(0, weight=1)
        self.tree = ttk.Treeview(
            tree_wrap, columns=("kind", "count"), show="tree headings",
            selectmode="browse")
        self.tree.heading("#0", text="Knowledge base")
        self.tree.heading("kind", text="Type")
        self.tree.heading("count", text="Records")
        self.tree.column("#0", width=235, minwidth=90)
        self.tree.column("kind", width=85, minwidth=45, anchor="w")
        self.tree.column("count", width=65, minwidth=40, anchor="e")
        tree_y = ttk.Scrollbar(tree_wrap, orient="vertical",
                               command=self.tree.yview)
        tree_x = ttk.Scrollbar(
            tree_panel, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=tree_y.set,
                            xscrollcommand=tree_x.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        tree_y.grid(row=0, column=1, sticky="ns")
        tree_x.grid(row=2, column=0, sticky="ew")
        self.tree.bind("<<TreeviewOpen>>", self._open_tree_branch)
        self.tree.bind("<<TreeviewSelect>>", self.select_record)
        self._bind_mousewheel(self.tree)

        ttk.Label(details_panel, text="Selected record",
                  font=("Segoe UI", 10, "bold")).grid(
                      row=0, column=0, sticky="w", pady=(0, 5))
        self.details = tk.Text(
            details_panel, wrap="none", state="disabled",
            font=("Consolas", 9), padx=8, pady=8, undo=False)
        details_y = ttk.Scrollbar(
            details_panel, orient="vertical", command=self.details.yview)
        details_x = ttk.Scrollbar(
            details_panel, orient="horizontal", command=self.details.xview)
        self.details.configure(yscrollcommand=details_y.set,
                               xscrollcommand=details_x.set)
        self.details.grid(row=1, column=0, sticky="nsew")
        details_y.grid(row=1, column=1, sticky="ns")
        details_x.grid(row=2, column=0, sticky="ew")
        self._bind_mousewheel(self.details)

        description_header = ttk.Frame(description_panel)
        description_header.grid(row=0, column=0, sticky="ew", pady=(0, 5))
        ttk.Label(description_header, text="Description",
                  font=("Segoe UI", 10, "bold")).pack(side="left")
        self.apply_button = ttk.Button(
            description_header, text="Apply", command=self.apply_description,
            state="disabled", width=6, padding=(2, 1))
        self.apply_button.pack(side="right")
        self.description = tk.Text(
            description_panel, wrap="word", font=("Segoe UI", 10),
            padx=8, pady=8, undo=True)
        desc_scroll = ttk.Scrollbar(
            description_panel, orient="vertical",
            command=self.description.yview)
        self.description.configure(yscrollcommand=desc_scroll.set)
        self.description.grid(row=1, column=0, sticky="nsew")
        desc_scroll.grid(row=1, column=1, sticky="ns")
        self._bind_mousewheel(self.description)
        self.description_hint = tk.StringVar(
            value="Select a record to view or edit its description.")
        ttk.Label(description_panel, textvariable=self.description_hint,
                  foreground="#666").grid(
                      row=2, column=0, sticky="w", pady=(3, 0))

        self.status = tk.StringVar(value="")
        status = ttk.Label(outer, textvariable=self.status,
                           style="Status.TLabel", relief="sunken",
                           anchor="w")
        status.pack(fill="x", pady=(8, 0))

    @staticmethod
    def _bind_mousewheel(widget):
        """Route wheel input only to the work area currently under the pointer."""
        def on_mousewheel(event):
            if getattr(event, "num", None) == 4:
                widget.yview_scroll(-1, "units")
            elif getattr(event, "num", None) == 5:
                widget.yview_scroll(1, "units")
            else:
                delta = getattr(event, "delta", 0)
                if delta:
                    units = int(-delta / 120)
                    if units == 0:
                        units = -1 if delta > 0 else 1
                    widget.yview_scroll(units, "units")
            return "break"

        widget.bind("<MouseWheel>", on_mousewheel)
        widget.bind("<Button-4>", on_mousewheel)
        widget.bind("<Button-5>", on_mousewheel)

    def _set_status(self, message):
        self.status.set(message)

    def _transport_connected(self):
        transport = getattr(self.scanner.repl, "transport", None)
        return bool(transport is not None and
                    getattr(transport, "connected", False))

    def _update_repl_state(self):
        connected = self._transport_connected()
        connecting = self._connect_worker is not None and self._connect_worker.is_alive()
        if connected:
            self.repl_indicator.itemconfigure(self.repl_dot, fill="#25834a")
            self.repl_text.set("Connected")
            transport = self.scanner.repl.transport
            self.repl_detail.set(
                "Connected to %s:%d — %s" %
                (transport.host, transport.port,
                 transport.hello or "WoT BigWorld REPL"))
            self.connect_button.configure(state="disabled")
            self.disconnect_button.configure(state="normal")
        elif connecting:
            self.repl_indicator.itemconfigure(self.repl_dot, fill="#b7791f")
            self.repl_text.set("Connecting...")
            self.repl_detail.set("Waiting for the server HELLO frame.")
            self.connect_button.configure(state="disabled")
            self.disconnect_button.configure(state="disabled")
        else:
            self.repl_indicator.itemconfigure(self.repl_dot, fill="#b7791f")
            self.repl_text.set("Not connected")
            self.repl_detail.set("TCP target: %s:%s" %
                (self.config.get("repl", {}).get("host", "127.0.0.1"),
                 self.config.get("repl", {}).get("port", 2222)))
            self.connect_button.configure(state="normal")
            self.disconnect_button.configure(state="disabled")

    def connect_repl(self):
        if self._transport_connected():
            return
        if self._connect_worker is not None and self._connect_worker.is_alive():
            return
        repl_config = self.config.get("repl", {})
        host = repl_config.get("host", "127.0.0.1")
        port = int(repl_config.get("port", 2222))
        timeout = float(repl_config.get("connect_timeout", 5.0))
        self._set_status("Connecting to the in-game REPL at %s:%d..." %
                         (host, port))
        self._update_repl_state()

        def worker():
            transport = TCPREPLTransport(host, port, timeout)
            try:
                hello = transport.connect()
                self._connect_results.put((True, transport, hello))
            except Exception as exc:
                transport.disconnect()
                self._connect_results.put((False, None, str(exc)))

        self._connect_worker = threading.Thread(
            target=worker, name="WoT-REPL-connect", daemon=True)
        self._connect_worker.start()
        self.root.after(100, self._poll_connect_result)

    def _poll_connect_result(self):
        try:
            success, transport, detail = self._connect_results.get_nowait()
        except queue.Empty:
            if self._connect_worker is not None and self._connect_worker.is_alive():
                self.root.after(100, self._poll_connect_result)
            else:
                self._connect_worker = None
                self._update_repl_state()
            return
        self._connect_worker = None
        if success:
            self.scanner.set_transport(transport)
            self._set_status("REPL connected. Server handshake completed.")
            self.logger.info("Connected to in-game REPL: %s", detail)
        else:
            self.scanner.set_transport(None)
            self._set_status("REPL connection failed: %s" % detail)
            self.logger.warning("REPL connection failed: %s", detail)
        self._update_repl_state()
        self._refresh_level_controls()

    def disconnect_repl(self):
        transport = getattr(self.scanner.repl, "transport", None)
        if transport is not None:
            try:
                transport.disconnect()
            except Exception:
                self.logger.exception("Error while disconnecting REPL")
        self.scanner.set_transport(None)
        self._update_repl_state()
        self._refresh_level_controls()
        self._set_status("REPL disconnected.")

    def _on_close(self):
        self.disconnect_repl()
        self.root.destroy()

    def _refresh_level_controls(self):
        active = self.scanner.active_level()
        for level, title in LEVEL_TITLES:
            button = self.level_buttons[level]
            if level == active:
                button.configure(state="disabled")
                self.level_state[level].set(
                    "Transport ready" if self._transport_connected()
                    else "Waiting for REPL")
            else:
                button.configure(state="disabled")
                self.level_state[level].set("Locked")

    def scan_request(self, level):
        if level != self.scanner.active_level():
            self._set_status("Research levels must be completed in order.")
            return
        if not self._transport_connected():
            self._set_status("Cannot scan: REPL transport is not connected.")
            self.logger.warning("Scan blocked for %s: no REPL transport", level)
            return
        # The real research pipeline is intentionally not represented as complete
        # until the REPL transport and validated level workflow are implemented.
        self._set_status("REPL connected; research pipeline is not yet enabled.")
        self.logger.info("Scan requested for %s; pipeline not enabled", level)

    def load_data(self):
        self.tree.delete(*self.tree.get_children())
        counts = self.data.counts()
        for level, title in LEVEL_TITLES:
            node = self.tree.insert(
                "", "end", text=title,
                values=("Level", counts.get(level, 0)), tags=("level",))
            self.tree.insert(node, "end", text="Expand to load records",
                             values=("", ""), tags=("placeholder",))
        self._set_status("WOTDATA index loaded. Expand a level to read its records.")
        self.logger.info("WOTDATA level index loaded")

    def _open_tree_branch(self, event=None):
        selection = self.tree.focus()
        if not selection:
            return
        values = self.tree.item(selection, "values")
        if not values or values[0] != "Level":
            return
        children = self.tree.get_children(selection)
        if children and self.tree.item(children[0], "tags") == ("placeholder",):
            self.tree.delete(children[0])
        else:
            return
        level = next((key for key, title in LEVEL_TITLES
                      if title == self.tree.item(selection, "text")), None)
        if not level:
            return
        try:
            page_size = int(self.config.get("storage", {}).get("page_size", 100))
            records = self.data.read_page(level, "records.jsonl", 0, page_size)
            for index, record in enumerate(records):
                record_id = str(record.get("id", ""))
                label = (record.get("name") or record.get("qualified_name")
                         or record.get("module") or record.get("title")
                         or record_id or "Record %d" % (index + 1))
                node = self.tree.insert(
                    selection, "end", text=str(label),
                    values=("Record", ""),
                    tags=("record",))
                self.records[node] = (level, record)
            if not records:
                self.tree.insert(selection, "end", text="No records in this level",
                                 values=("", ""), tags=("placeholder",))
            self._set_status("%s: loaded %d records (first page)." %
                             (level, len(records)))
        except Exception:
            self.logger.exception("Failed to load WOTDATA level %s", level)
            self._set_status("Could not load this WOTDATA branch; see log/log.txt.")

    def select_record(self, event=None):
        selection = self.tree.selection()
        if not selection:
            return
        node = selection[0]
        if node not in self.records:
            self.selected_record_id = None
            self.apply_button.configure(state="disabled")
            self.description_hint.set("Select a record to edit its description.")
            self._set_text(self.details, "")
            self.description.delete("1.0", "end")
            return
        level, record = self.records[node]
        record_id = str(record.get("id", ""))
        self.selected_record_id = record_id if record_id else None
        self._set_text(self.details, json.dumps(
            record, ensure_ascii=False, indent=2, sort_keys=True))
        self.description.delete("1.0", "end")
        if self.selected_record_id is not None:
            self.description.insert(
                "1.0", self.descriptions.get(self.selected_record_id, ""))
            self.apply_button.configure(state="normal")
            self.description_hint.set("ID: " + self.selected_record_id)
        else:
            self.apply_button.configure(state="disabled")
            self.description_hint.set(
                "This record has no stable ID; description cannot be saved.")

    @staticmethod
    def _set_text(widget, value):
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", value)
        widget.configure(state="disabled")

    def _load_descriptions(self):
        try:
            if self.description_path.exists():
                loaded = json.loads(
                    self.description_path.read_text(encoding="utf-8"))
                if isinstance(loaded, dict):
                    self.descriptions = loaded
        except Exception:
            self.logger.exception("Could not load descriptions file")

    def apply_description(self):
        record_id = self.selected_record_id
        if not record_id:
            return
        self.descriptions[record_id] = self.description.get(
            "1.0", "end-1c")
        temp_path = self.description_path.with_suffix(".json.tmp")
        try:
            temp_path.write_text(json.dumps(
                self.descriptions, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8")
            temp_path.replace(self.description_path)
            self.logger.info("Description saved for record %s", record_id)
            self.description_hint.set("Saved for ID: " + record_id)
            self._set_status("Description saved.")
        except Exception:
            self.logger.exception("Could not save description for %s", record_id)
            self._set_status("Description save failed; see log/log.txt.")
            messagebox.showerror(
                "Save error", "Could not save Description. See log/log.txt.")


def main():
    config, logger, data = bootstrap()
    root = tk.Tk()
    App(root, config, logger, data)
    root.mainloop()


if __name__ == "__main__":
    main()
