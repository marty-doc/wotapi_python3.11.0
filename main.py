"""WoT API Scanner — main GUI and application bootstrap."""
import json
import logging
import os
import sys
import queue
import threading
import tkinter as tk
import tkinter.font as tkfont
from tkinter import filedialog, messagebox, ttk
from pathlib import Path

from include.manager_protocol import ProcessWorker, ProcessDataManagerProxy
from include.manager_workers import data_manager_worker, scanner_manager_worker
from include.client_source import inventory_client_tree, copy_selected_client_files, save_inventory
from include.resource_workspace import (
    workspace_root, list_zip_members, extract_zip_members,
    decode_packed_resource, decompile_pyc_resource,
)

BASE = Path(__file__).resolve().parent
MAX_WOTDATA_FILE_BYTES = 99 * 1000 * 1000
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
    for folder in ("include", "log", "wotdata", "res"):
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

    data_root = BASE / config["paths"]["wotdata"]
    data_worker = ProcessWorker(
        data_manager_worker, args=(str(data_root),),
        name="wotdata-manager", logger=logger)
    data_worker.scanner_reply_queue = data_worker.context.Queue()
    data_worker.args = (str(data_root), data_worker.scanner_reply_queue)
    try:
        data_worker.start()
    except Exception:
        logger.exception("Could not start WOTDATA manager process")
    data = ProcessDataManagerProxy(data_worker, data_root)
    logger.info("Application initialized; WOTDATA manager PID=%s",
                data_worker.status().get("pid"))
    return config, logger, data


class App:
    def __init__(self, root, config, logger, data):
        self.root = root
        self.config = config
        self.logger = logger
        self.data = data
        self.data_worker = data.worker
        repl_config = self.config.get("repl", {})
        self.scanner_worker = ProcessWorker(
            scanner_manager_worker,
            args=(repl_config.get("host", "127.0.0.1"),
                  int(repl_config.get("port", 2222)),
                  float(repl_config.get("connect_timeout", 5.0)),
                  self.data_worker.inbox,
                  self.data_worker.scanner_reply_queue),
            name="wotscaner-manager", logger=logger)
        try:
            self.scanner_worker.start()
        except Exception:
            self.logger.exception("Could not start scanner manager process")
        self.scanner_status = {"active_level": LEVEL_TITLES[0][0],
                               "levels": {}, "state": "IDLE"}
        self._repl_connected = False
        self._connect_request_id = None
        self._disconnect_request_id = None
        self._scan_request_id = None
        self._status_request_id = None
        self._active_scan_level = None
        self._data_callbacks = {}
        self._client_inventory = []
        self._client_job_thread = None
        self._client_job_queue = queue.Queue()
        self.records = {}
        self.tree_actions = {}
        self.descriptions = {}
        self.selected_record_id = None
        self.description_path = data.root / "descriptions.json"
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
        ui = self.config.get("ui", {})
        family = ui.get("font_family", "Courier New")
        size = int(ui.get("font_size", 8))
        weight = ui.get("font_weight", "normal")
        self.ui_font = tkfont.Font(
            family=family, size=size, weight=weight)
        # Tk widgets and ttk widgets inherit one shared application font.
        self.root.option_add("*Font", self.ui_font)
        self.root.option_add("*Text.Font", self.ui_font)
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure(".", font=self.ui_font)
        style.configure("AppTitle.TLabel", font=self.ui_font)
        style.configure("Section.TLabelframe.Label", font=self.ui_font)
        style.configure("Level.TButton", font=self.ui_font, padding=(7, 6))
        style.configure("Status.TLabel", font=self.ui_font, padding=(8, 4))
        style.configure("Treeview", rowheight=20, font=self.ui_font)
        style.configure("Treeview.Heading", font=self.ui_font)

    def _build_layout(self):
        outer = ttk.Frame(self.root, padding=10)
        outer.pack(fill="both", expand=True)

        # One button and independent progress/status bar per research level.
        scan_box = ttk.LabelFrame(
            outer,
            text="Research levels",
            style="Section.TLabelframe",
            padding=8,
        )
        scan_box.pack(fill="x", pady=(0, 8))
        self.level_buttons = {}
        self.resume_buttons = {}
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
            resume_button = ttk.Button(
                line, text="Continue", style="Level.TButton",
                command=lambda value=level: self.scan_request(
                    value, resume=True), width=11)
            resume_button.pack(side="left", padx=(4, 0))
            self.resume_buttons[level] = resume_button
            progress = ttk.Progressbar(line, mode="determinate",
                                       maximum=100, length=250)
            progress.pack(side="left", fill="x", expand=True, padx=(10, 8))
            state = tk.StringVar(value="Locked")
            ttk.Label(line, textvariable=state, width=18,
                      anchor="w").pack(side="right")
            self.level_buttons[level] = button
            self.level_progress[level] = progress
            self.level_state[level] = state

        # Local client source is independent from the live REPL and from the
        # existing WoT client res browser component.
        source_cfg = self.config.setdefault("client_source", {})
        source_box = ttk.LabelFrame(
            outer, text="WoT Client — Research Source",
            style="Section.TLabelframe", padding=6)
        source_box.pack(fill="x", pady=(0, 8))
        self.client_root_var = tk.StringVar(value=source_cfg.get("root_path", ""))
        ttk.Label(source_box, text="Client folder:").pack(side="left")
        self.client_path_entry = ttk.Entry(source_box, textvariable=self.client_root_var)
        self.client_path_entry.pack(side="left", fill="x", expand=True, padx=(6, 6))
        browse_button = ttk.Button(
            source_box, text="Browse...", command=self.browse_client_root)
        browse_button.pack(side="left", padx=(0, 4))
        self.client_inventory_button = ttk.Button(
            source_box, text="Inventory", command=self.start_client_inventory)
        self.client_inventory_button.pack(side="left", padx=(0, 4))
        self.package_browser_button = ttk.Button(
            source_box, text="Browse .pkg...", command=self.open_package_browser)
        self.package_browser_button.pack(side="left", padx=(0, 4))
        self.client_copy_button = ttk.Button(
            source_box, text="Copy selected...", command=self.open_client_copy_dialog,
            state="disabled")
        self.client_copy_button.pack(side="left")
        self.client_source_status = tk.StringVar(value="No local client inventory yet.")
        ttk.Label(source_box, textvariable=self.client_source_status,
                  foreground="#666").pack(anchor="w", pady=(4, 0))
        workspace_row = ttk.Frame(source_box)
        workspace_row.pack(fill="x", pady=(4, 0))
        self.resource_workspace = workspace_root(__file__)
        ttk.Label(workspace_row, text="Local research workspace:").pack(side="left")
        ttk.Label(workspace_row, text=str(self.resource_workspace),
                  foreground="#245b8a").pack(side="left", padx=(5, 8))
        ttk.Button(workspace_row, text="Open res",
                   command=self.open_resource_workspace).pack(side="right")

        # Left controls: REPL toggle above the WOTDATA load button.

        action_row = ttk.Frame(outer)
        action_row.pack(fill="x", pady=(0, 8))
        left_actions = ttk.Frame(action_row)
        left_actions.pack(side="left", anchor="w")

        repl_row = ttk.Frame(left_actions)
        repl_row.pack(anchor="w", pady=(0, 3))
        self.repl_indicator = tk.Canvas(
            repl_row, width=14, height=14, highlightthickness=0)
        self.repl_indicator.pack(side="left", padx=(1, 4))
        self.repl_dot = self.repl_indicator.create_oval(
            2, 2, 12, 12, fill="#b7791f", outline="")
        self.repl_button = ttk.Button(
            repl_row, text="Connect", command=self.toggle_repl,
            width=11)
        self.repl_button.pack(side="left", padx=2)

        self.load_button = ttk.Button(
            left_actions, text="Load WOT DATA", command=self.load_data)
        self.load_button.pack(anchor="w")

        # Center status area: activity bar above the current status text.
        status_area = ttk.Frame(action_row, relief="sunken", padding=(8, 5))
        status_area.pack(side="left", fill="both", expand=True, padx=8)
        status_area.grid_columnconfigure(0, weight=1)
        self.status_progress = ttk.Progressbar(
            status_area, mode="indeterminate", maximum=100)
        self.status_progress.grid(row=0, column=0, sticky="ew", pady=(0, 4))
        self.status = tk.StringVar(value="")
        status = ttk.Label(status_area, textvariable=self.status,
                           style="Status.TLabel", anchor="w")
        status.grid(row=1, column=0, sticky="ew")

        # Three equal work areas. Shared grid rows keep all viewports aligned.
        work = ttk.Frame(outer)
        work.pack(fill="both", expand=True)
        for column in range(3):
            work.grid_columnconfigure(column, weight=1, uniform="work_panels")
        work.grid_rowconfigure(0, weight=1)

        tree_panel = ttk.Frame(work, padding=(4, 0, 4, 0))
        details_panel = ttk.Frame(work, padding=(4, 0, 4, 0))
        description_panel = ttk.Frame(work, padding=(4, 0, 4, 0))
        for column, panel in enumerate(
                (tree_panel, details_panel, description_panel)):
            panel.grid(row=0, column=column, sticky="nsew")
            panel.grid_columnconfigure(0, weight=1)
            panel.grid_rowconfigure(0, minsize=30, weight=0)
            panel.grid_rowconfigure(1, weight=1)
            panel.grid_rowconfigure(2, minsize=24, weight=0)

        tree_header = ttk.Frame(tree_panel)
        tree_header.grid(row=0, column=0, sticky="nsew", pady=(0, 5))
        tree_header.grid_columnconfigure(1, weight=1)
        # Placeholder button reserved for future WOT DATA tools.
        self.tool_button = ttk.Button(
            tree_header, text="Tool", width=7, command=lambda: None)
        self.tool_button.grid(row=0, column=0, sticky="w")
        ttk.Label(tree_header, text="Wot data",
                  font=self.ui_font, anchor="center").grid(
                      row=0, column=1, sticky="nsew")
        tree_wrap = ttk.Frame(tree_panel)
        tree_wrap.grid(row=1, column=0, rowspan=2, sticky="nsew")
        tree_wrap.grid_rowconfigure(0, weight=1)
        tree_wrap.grid_rowconfigure(1, minsize=24, weight=0)
        tree_wrap.grid_columnconfigure(0, weight=1)
        tree_wrap.grid_columnconfigure(1, minsize=18, weight=0)
        # Compact hierarchy: level -> object type (total) -> records.
        self.tree = ttk.Treeview(
            tree_wrap, show="tree", selectmode="browse")
        self.tree.column("#0", width=300, minwidth=90, stretch=False)
        self._tree_content_width = 300
        self._tree_font = self.ui_font
        self.tree_y = ttk.Scrollbar(
            tree_wrap, orient="vertical", command=self.tree.yview)
        self.tree_x = ttk.Scrollbar(
            tree_wrap, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=self.tree_y.set,
                            xscrollcommand=self.tree_x.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        self.tree_y.grid(row=0, column=1, sticky="ns")
        self.tree_x.grid(row=1, column=0, sticky="ew")
        self.tree.bind("<<TreeviewOpen>>", self._open_tree_branch)
        self.tree.bind("<Configure>", self._schedule_tree_scrollbar_refresh)
        self.tree.bind(
            "<<TreeviewClose>>", self._schedule_tree_scrollbar_refresh
        )
        self.tree.bind("<<TreeviewSelect>>", self.select_record)
        self._bind_mousewheel(self.tree)

        ttk.Label(details_panel, text="Selected info",
                  font=self.ui_font, anchor="center").grid(
                      row=0, column=0, sticky="nsew", pady=(0, 5))
        self.details = tk.Text(
            details_panel, wrap="none", state="disabled",
            font=self.ui_font, padx=8, pady=8, undo=False)
        self.details_y = ttk.Scrollbar(
            details_panel, orient="vertical", command=self.details.yview)
        details_x = ttk.Scrollbar(
            details_panel, orient="horizontal", command=self.details.xview)
        self.details.configure(yscrollcommand=self.details_y.set,
                               xscrollcommand=details_x.set)
        self.details.grid(row=1, column=0, sticky="nsew")
        self.details_y.grid(row=1, column=1, sticky="ns")
        details_x.grid(row=2, column=0, sticky="ew")
        self._bind_mousewheel(self.details)

        description_header = ttk.Frame(description_panel, height=30)
        description_header.grid(row=0, column=0, sticky="ew", pady=(0, 5))
        description_header.pack_propagate(False)
        ttk.Label(description_header, text="Selected description",
                  font=self.ui_font).place(
                      relx=0.5, rely=0.5, anchor="center")
        self.apply_button = ttk.Button(
            description_header, text="Apply", command=self.apply_description,
            state="disabled", width=6, padding=(2, 1))
        self.apply_button.pack(side="right", anchor="center")
        self.description = tk.Text(
            description_panel, wrap="word", font=self.ui_font,
            padx=8, pady=8, undo=True)
        self.description_y = ttk.Scrollbar(
            description_panel, orient="vertical",
            command=self.description.yview)
        self.description.configure(yscrollcommand=self.description_y.set)
        self.description.grid(row=1, column=0, sticky="nsew")
        self.description_y.grid(row=1, column=1, sticky="ns")
        self._bind_mousewheel(self.description)
        self.description_hint = tk.StringVar(
            value="Select a record to view or edit its description.")
        ttk.Label(description_panel, textvariable=self.description_hint,
                  foreground="#666").grid(
                      row=2, column=0, sticky="w", pady=(3, 0))

    @staticmethod
    def _bind_mousewheel(widget):
        """Route wheel input to the work area under the pointer."""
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

    def open_resource_workspace(self):
        """Open the project-local resource workspace, never the game folder."""
        self.resource_workspace.mkdir(parents=True, exist_ok=True)
        try:
            if os.name == "nt":
                os.startfile(str(self.resource_workspace))
            elif sys.platform == "darwin":
                import subprocess
                subprocess.Popen(["open", str(self.resource_workspace)])
            else:
                import subprocess
                subprocess.Popen(["xdg-open", str(self.resource_workspace)])
        except Exception as exc:
            self.logger.exception("Could not open project res directory")
            messagebox.showerror("Open res", str(exc))

    def browse_client_root(self):
        selected = filedialog.askdirectory(
            title="Select World of Tanks client folder",
            initialdir=self.client_root_var.get().strip() or str(Path.home()))
        if selected:
            self.client_root_var.set(selected)
            self.config.setdefault("client_source", {})["root_path"] = selected
            self.save_main_config()

    def _client_packages_dir(self):
        root = Path(self.client_root_var.get().strip()).expanduser()
        packages = root / "res" / "packages"
        if not root.is_dir():
            raise ValueError("Select an existing World of Tanks installation folder.")
        if not packages.is_dir():
            raise ValueError("The selected folder does not contain res/packages.")
        return packages

    def open_package_browser(self):
        """Discover client packages and provide a virtual member browser."""
        try:
            packages_dir = self._client_packages_dir()
        except Exception as exc:
            messagebox.showerror("WoT packages", str(exc), parent=self.root)
            return
        packages = sorted(
            (path for path in packages_dir.iterdir()
             if path.is_file() and path.suffix.lower() == ".pkg"),
            key=lambda path: path.name.lower())
        if not packages:
            messagebox.showinfo(
                "WoT packages", "No .pkg files found in %s" % packages_dir,
                parent=self.root)
            return

        window = tk.Toplevel(self.root)
        window.title("World of Tanks package browser")
        window.geometry("760x480")
        window.transient(self.root)
        ttk.Label(
            window, text="Packages found in %s" % packages_dir
        ).pack(anchor="w", padx=8, pady=6)
        body = ttk.Frame(window, padding=(8, 0, 8, 8))
        body.pack(fill="both", expand=True)
        body.rowconfigure(0, weight=1)
        body.columnconfigure(0, weight=1)
        listing = tk.Listbox(body, exportselection=False)
        scroll = ttk.Scrollbar(body, orient="vertical", command=listing.yview)
        listing.configure(yscrollcommand=scroll.set)
        listing.grid(row=0, column=0, sticky="nsew")
        scroll.grid(row=0, column=1, sticky="ns")
        for package in packages:
            try:
                size = package.stat().st_size
            except OSError:
                size = 0
            listing.insert("end", "%s  |  %.1f MiB" %
                           (package.name, size / float(1024 * 1024)))
        footer = ttk.Frame(window, padding=8)
        footer.pack(fill="x")
        ttk.Label(footer, text="%d package files" % len(packages)).pack(side="left")

        def browse_selected():
            indexes = listing.curselection()
            if not indexes:
                messagebox.showinfo(
                    "Select package", "Select a .pkg package first.", parent=window)
                return
            package = packages[indexes[0]]
            try:
                members = list_zip_members(package)
            except Exception as exc:
                messagebox.showerror(
                    "Package format", "%s\\n\\n%s" % (package.name, exc),
                    parent=window)
                self.logger.exception("Could not index package %s", package)
                return
            self._open_package_members(package, members)
        ttk.Button(footer, text="Open package", command=browse_selected).pack(
            side="right", padx=(4, 0))
        ttk.Button(footer, text="Close", command=window.destroy).pack(side="right")

    def _open_package_members(self, package, members):
        """Show virtual package paths and export selected members to res/."""
        window = tk.Toplevel(self.root)
        window.title("Package contents — %s" % package.name)
        window.geometry("900x600")
        window.transient(self.root)
        ttk.Label(
            window,
            text="Select files or folders' contents. Paths are restored below project res/."
        ).pack(anchor="w", padx=8, pady=6)
        body = ttk.Frame(window, padding=(8, 0, 8, 8))
        body.pack(fill="both", expand=True)
        body.rowconfigure(0, weight=1)
        body.columnconfigure(0, weight=1)
        listing = tk.Listbox(body, selectmode="extended", exportselection=False)
        scroll = ttk.Scrollbar(body, orient="vertical", command=listing.yview)
        listing.configure(yscrollcommand=scroll.set)
        listing.grid(row=0, column=0, sticky="nsew")
        scroll.grid(row=0, column=1, sticky="ns")
        for member in members:
            listing.insert("end", "%s  |  %s bytes" % (
                member["member_path"], member["size"]))
        footer = ttk.Frame(window, padding=8)
        footer.pack(fill="x")
        ttk.Label(footer, text="%d files in package" % len(members)).pack(side="left")

        def select_all():
            listing.selection_set(0, "end")

        def export_selected():
            indexes = list(listing.curselection())
            if not indexes:
                messagebox.showinfo(
                    "Export package files", "Select at least one member.", parent=window)
                return
            selected = [members[index]["member_path"] for index in indexes]
            destination = workspace_root(__file__)
            try:
                extracted = extract_zip_members(
                    package, destination, selected,
                    overwrite=False,
                    max_member_bytes=int(self.config.get("client_source", {}).get(
                        "package_max_member_bytes", 536870912)),
                    max_total_bytes=int(self.config.get("client_source", {}).get(
                        "package_max_total_bytes", 2147483648)))
                decoded_count = 0
                decompiled_count = 0
                python27_valid_count = 0
                python27_invalid_count = 0
                decode_errors = []
                for item in extracted:
                    try:
                        source_path = Path(item["path"])
                        if source_path.suffix.lower() in (".pyc", ".pyo"):
                            result = decompile_pyc_resource(
                                source_path, destination)
                            if result.get("decompiled"):
                                decompiled_count += 1
                                if result.get("python27_compatible"):
                                    python27_valid_count += 1
                                else:
                                    python27_invalid_count += 1
                        else:
                            result = decode_packed_resource(
                                source_path, destination)
                            if result.get("decoded"):
                                decoded_count += 1
                    except Exception as decode_error:
                        decode_errors.append("%s: %s" % (
                            item["relative_path"], decode_error))
                        self.logger.exception(
                            "Resource decoding/decompilation failed: %s",
                            item["relative_path"])
            except FileExistsError as exc:
                messagebox.showwarning(
                    "Existing file preserved",
                    "%s\\n\\nNo existing file was overwritten. Resolve the conflict "
                    "explicitly before retrying." % exc, parent=window)
                return
            except Exception as exc:
                self.logger.exception("Package extraction failed: %s", package)
                messagebox.showerror("Package extraction failed", str(exc), parent=window)
                return
            error_count = len(decode_errors)
            self.client_source_status.set(
                "Exported %d files; XML decoded %d; PYCs decompiled %d "
                "(Python 2.7 syntax valid %d, review %d); errors %d." %
                (len(extracted), decoded_count, decompiled_count,
                 python27_valid_count, python27_invalid_count, error_count))
            self._set_status(
                "Exported %d files from %s; XML decoded %d; PYCs decompiled %d "
                "(Python 2.7 valid %d, review %d); errors %d." %
                (len(extracted), package.name, decoded_count, decompiled_count,
                 python27_valid_count, python27_invalid_count, error_count))
            self.logger.info(
                "Exported %d members from %s into %s; XML decoded=%d PYCs decompiled=%d "
                "Python27-valid=%d review=%d errors=%d",
                len(extracted), package, destination, decoded_count,
                decompiled_count, python27_valid_count, python27_invalid_count,
                error_count)
            details = (
                "Exported %d files; decoded %d PackedSection XML files; "
                "decompiled %d Python bytecode files. Python 2.7.18 syntax: "
                "%d valid, %d need review. Errors: %d. Original package was not modified."
            ) % (len(extracted), decoded_count, decompiled_count,
                 python27_valid_count, python27_invalid_count, error_count)
            if decode_errors:
                details += "\n\n" + "\n".join(decode_errors[:5])
            messagebox.showinfo(
                "Export complete", details, parent=window)
        ttk.Button(footer, text="Select all", command=select_all).pack(
            side="right", padx=(4, 0))
        ttk.Button(footer, text="Export selected to res", command=export_selected).pack(
            side="right", padx=(4, 0))
        ttk.Button(footer, text="Close", command=window.destroy).pack(side="right")

    def save_main_config(self):
        path = BASE / "main_config.json"
        temporary = path.with_suffix(".json.tmp")
        temporary.write_text(
            json.dumps(self.config, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8")
        temporary.replace(path)

    def start_client_inventory(self):
        if (self._client_job_thread is not None and
                self._client_job_thread.is_alive()):
            self._set_status("A local client-source task is already running.")
            return
        root = Path(self.client_root_var.get().strip()).expanduser()
        if not root.is_dir():
            messagebox.showerror(
                "Client folder",
                "Select an existing World of Tanks client folder.")
            return
        self.config.setdefault("client_source", {})["root_path"] = str(root)
        self.save_main_config()
        self.client_inventory_button.configure(state="disabled")
        self.client_copy_button.configure(state="disabled")
        self.client_source_status.set("Scanning local files...")
        self.status_progress.start(12)
        self._set_status(
            "Building local client inventory; REPL remains independent.")

        def run():
            try:
                entries = inventory_client_tree(
                    str(root), max_files=int(self.config.get("client_source", {}).get(
                        "max_inventory_files", 200000)))
                self._client_job_queue.put((entries, None))
            except Exception as exc:
                self._client_job_queue.put((None, exc))
        self._client_job_thread = threading.Thread(
            target=run, name="client-source-inventory", daemon=True)
        self._client_job_thread.start()
        self.root.after(150, self._poll_client_job)

    def _poll_client_job(self):
        try:
            entries, error = self._client_job_queue.get_nowait()
        except queue.Empty:
            if self._client_job_thread is not None and self._client_job_thread.is_alive():
                self.root.after(150, self._poll_client_job)
            return
        self.status_progress.stop()
        self.client_inventory_button.configure(state="normal")
        if error is not None:
            self.client_source_status.set("Inventory failed.")
            self._set_status("Client inventory failed: %s" % error)
            self.logger.error("Local client inventory failed: %s", error)
            return
        self._client_inventory = entries
        inventory_dir = BASE / self.config.get("client_source", {}).get(
            "inventory_dir", "wotdata/local_sources")
        inventory_path = inventory_dir / "client_inventory.jsonl"
        try:
            save_inventory(inventory_path, entries)
            self.client_source_status.set(
                "%d files inventoried. Select files to copy into project res." % len(entries))
            self.client_copy_button.configure(state="normal" if entries else "disabled")
            self._set_status("Client inventory complete: %d files." % len(entries))
            self.logger.info("Client inventory completed: %d files from %s",
                             len(entries), self.client_root_var.get())
        except Exception as exc:
            self._set_status("Inventory created but could not be saved: %s" % exc)
            self.logger.exception("Could not save local client inventory")

    def open_client_copy_dialog(self):
        if not self._client_inventory:
            self._set_status("Run client Inventory first.")
            return
        window = tk.Toplevel(self.root)
        window.title("Select client files to copy into project res")
        window.geometry("850x520")
        window.transient(self.root)
        ttk.Label(window, text=(
            "Select files explicitly. Originals in the installed game folder are never modified."
        )).pack(fill="x", padx=8, pady=8)
        body = ttk.Frame(window, padding=(8, 0, 8, 8))
        body.pack(fill="both", expand=True)
        body.rowconfigure(0, weight=1)
        body.columnconfigure(0, weight=1)
        listing = tk.Listbox(body, selectmode="extended", exportselection=False)
        scroll = ttk.Scrollbar(body, orient="vertical", command=listing.yview)
        listing.configure(yscrollcommand=scroll.set)
        listing.grid(row=0, column=0, sticky="nsew")
        scroll.grid(row=0, column=1, sticky="ns")
        for entry in self._client_inventory:
            listing.insert("end", "%s | %s bytes | %s" % (
                entry["relative_path"], entry["size"], entry["category"]))
        footer = ttk.Frame(window, padding=8)
        footer.pack(fill="x")
        ttk.Label(
            footer,
            text="%d files available; Ctrl/Shift selects multiple." %
            len(self._client_inventory)).pack(side="left")

        def copy_now():
            indexes = list(listing.curselection())
            if not indexes:
                messagebox.showinfo("Copy files", "Select at least one file.", parent=window)
                return
            selected = [self._client_inventory[index] for index in indexes]
            destination = workspace_root(__file__)
            try:
                copied = copy_selected_client_files(
                    self.client_root_var.get(), str(destination), selected)
            except Exception as exc:
                self.logger.exception("Client file copy failed")
                messagebox.showerror("Copy failed", str(exc), parent=window)
                return
            window.destroy()
            self.client_source_status.set("Copied %d files into %s." % (
                len(copied), destination))
            self._set_status("Copied %d selected client files into project res." % len(copied))
            self.logger.info("Copied %d client files into %s", len(copied), destination)
        ttk.Button(footer, text="Copy selected", command=copy_now).pack(side="right", padx=(4, 0))
        ttk.Button(footer, text="Cancel", command=window.destroy).pack(side="right")

    def _set_status(self, message):
        self.status.set(message)

    def _transport_connected(self):
        return bool(self._repl_connected)

    def _update_repl_state(self):
        connected = self._transport_connected()
        connecting = self._connect_request_id is not None
        if connected:
            self.repl_indicator.itemconfigure(self.repl_dot, fill="#25834a")
            self.repl_button.configure(text="Disconnect", state="normal")
        elif connecting:
            self.repl_indicator.itemconfigure(self.repl_dot, fill="#b7791f")
            self.repl_button.configure(text="Connecting...", state="disabled")
        else:
            self.repl_indicator.itemconfigure(self.repl_dot, fill="#b7791f")
            self.repl_button.configure(text="Connect", state="normal")

    def toggle_repl(self):
        if self._transport_connected():
            self.disconnect_repl()
        else:
            self.connect_repl()

    def connect_repl(self):
        if self._transport_connected() or self._connect_request_id is not None:
            return
        repl_config = self.config.get("repl", {})
        host = repl_config.get("host", "127.0.0.1")
        port = int(repl_config.get("port", 2222))
        self._set_status("Connecting to the in-game REPL at %s:%d..." %
                         (host, port))
        self.status_progress.start(12)
        self._update_repl_state()
        try:
            self._connect_request_id = self.scanner_worker.send("CONNECT", {})
        except Exception as exc:
            self.status_progress.stop()
            self._set_status("REPL connection request failed: %s" % exc)
            self.logger.exception("Could not request REPL connection")
        self.root.after(100, self._poll_scanner_messages)

    def _poll_scanner_messages(self):
        try:
            self._poll_data_messages()
            messages = self.scanner_worker.poll()
            for message in messages:
                kind = message.get("kind")
                request_id = message.get("id")
                payload = message.get("payload", {})
                if kind == "HEARTBEAT":
                    continue
                if kind == "EVENT":
                    event_name = payload.get("event")
                    event_data = payload.get("payload", {})
                    if event_name in ("scan_progress", "module_progress"):
                        level = event_data.get(
                            "level", self._active_scan_level)
                        percent = int(event_data.get("percent", 0))
                        if level in self.level_progress:
                            self.level_progress[level]["value"] = max(
                                0, min(100, percent))
                            self.level_state[level].set(
                                "Scanning" if percent < 100 else "Finishing")
                        message_text = (
                            event_data.get("message")
                            or event_data.get("module"))
                        if message_text:
                            self._set_status("%s: %s (%d%%)" % (
                                level, message_text, percent))
                    elif event_name == "error":
                        self.logger.error(
                            "Scanner event error: %s", event_data.get("error"))
                    continue
                if request_id == self._connect_request_id:
                    self._connect_request_id = None
                    self.status_progress.stop()
                    if kind == "RESULT":
                        result = payload.get("result", {})
                        self._repl_connected = bool(result.get("connected"))
                        self.scanner_status = result.get("status") or self.scanner_status
                        self._set_status("REPL connected. Server handshake completed.")
                        self.logger.info("Connected to in-game REPL: %s",
                                         result.get("hello"))
                    else:
                        self._repl_connected = False
                        self._set_status("REPL connection failed: %s" %
                                         payload.get("error", "worker error"))
                        self.logger.warning("REPL connection failed: %s",
                                            payload.get("error"))
                    self._update_repl_state()
                    self._refresh_level_controls()
                elif request_id == self._scan_request_id:
                    level = self._active_scan_level
                    self._scan_request_id = None
                    self._active_scan_level = None
                    self.status_progress.stop()
                    if kind == "RESULT":
                        result = payload.get("result", {})
                        status = result.get("status")
                        if isinstance(status, dict):
                            self.scanner_status = status
                        if level in self.level_progress:
                            self.level_progress[level]["value"] = 100
                            self.level_state[level].set("Complete")
                        self._set_status(
                            "Research completed: %s; saved %d records." % (
                                level, result.get("records", 0)))
                        self.logger.info("Level scan completed: %s; %s",
                                         level, result)
                    else:
                        error = payload.get("error", "worker error")
                        if level in self.level_state:
                            self.scanner_status.setdefault("levels", {})[
                                level] = "ERROR"
                            self.level_state[level].set("Error — retry")
                        self._set_status("Research failed at %s: %s" % (
                            level, error))
                        self.logger.error(
                            "Level scan failed at %s: %s\n%s",
                            level, error, payload.get("traceback", ""))
                    self._refresh_level_controls()
                    # A failed SCAN_LEVEL response contains only the exception;
                    # refresh the authoritative manager state before enabling
                    # the next retry button. This also repairs stale active_level.
                    try:
                        if (kind != "RESULT" and
                                self.scanner_worker.status().get("state") == "RUNNING"):
                            self._status_request_id = self.scanner_worker.send(
                                "STATUS", {})
                    except Exception:
                        self.logger.exception(
                            "Could not request scanner status after level scan")
                elif request_id == self._status_request_id:
                    self._status_request_id = None
                    if kind == "RESULT":
                        status = payload.get("result")
                        if isinstance(status, dict):
                            self.scanner_status = status
                            self._refresh_level_controls()
                    else:
                        self.logger.error(
                            "Could not refresh scanner status: %s",
                            payload.get("error", "worker error"))
                elif request_id == self._disconnect_request_id:
                    self._disconnect_request_id = None
                    self._repl_connected = False
                    self._update_repl_state()
                    self._refresh_level_controls()
                elif kind == "RESULT":
                    result = payload.get("result")
                    if isinstance(result, dict) and "active_level" in result:
                        self.scanner_status.update(result)
                elif kind == "ERROR":
                    self.logger.error(
                        "Scanner worker error: %s",
                        payload.get("traceback", payload.get("error")))
                    self._set_status("Scanner error: %s" %
                                     payload.get("error", "unknown error"))
        except Exception:
            self.logger.exception("Failed to poll scanner process")
        scanner_state = self.scanner_worker.status().get("state")
        if (scanner_state in ("ERROR", "STOPPED") and
                (self._connect_request_id is not None
                 or self._scan_request_id is not None
                 or self._repl_connected)):
            self._connect_request_id = None
            self._scan_request_id = None
            self._active_scan_level = None
            self.status_progress.stop()
            self._repl_connected = False
            self._set_status("Scanner manager process is unavailable; see log/log.txt.")
            self._update_repl_state()
            self._refresh_level_controls()
        if self.root.winfo_exists():
            self.root.after(100, self._poll_scanner_messages)

    def disconnect_repl(self):
        self.status_progress.stop()
        if self.scanner_worker.status().get("state") == "RUNNING":
            try:
                self._disconnect_request_id = self.scanner_worker.send("DISCONNECT", {})
            except Exception:
                self.logger.exception("Could not request REPL disconnect")
        self._repl_connected = False
        self._update_repl_state()
        self._refresh_level_controls()
        self._set_status("REPL disconnect requested.")

    def _on_close(self):
        try:
            self.disconnect_repl()
            self.scanner_worker.close()
        except Exception:
            self.logger.exception("Error stopping scanner process")
        try:
            self.data_worker.close()
        except Exception:
            self.logger.exception("Error stopping WOTDATA process")
        self.root.destroy()

    def _refresh_level_controls(self):
        active = self.scanner_status.get("active_level", LEVEL_TITLES[0][0])
        states = self.scanner_status.get("levels", {})
        busy = self._scan_request_id is not None
        for level, title in LEVEL_TITLES:
            button = self.level_buttons[level]
            resume_button = self.resume_buttons[level]
            state = states.get(
                level, "READY" if level == active else "LOCKED")
            # Completed levels remain available for refresh scans. The
            # first incomplete level is the only forward-progress target.
            if ((state == "COMPLETE" or level == active) and
                    self._transport_connected() and not busy):
                button.configure(state="normal")
            else:
                button.configure(state="disabled")

            # Show Continue only while this level is not fully complete.
            if state == "COMPLETE":
                if resume_button.winfo_manager():
                    resume_button.pack_forget()
            else:
                if not resume_button.winfo_manager():
                    resume_button.pack(
                        side="left", padx=(4, 0),
                        before=self.level_progress[level])
                can_continue = (
                    level == active and
                    state in ("READY", "ERROR") and
                    self._transport_connected() and not busy)
                resume_button.configure(
                    state="normal" if can_continue else "disabled")

            labels = {
                "READY": "Ready" if self._transport_connected()
                         else "Waiting for REPL",
                "RUNNING": "Scanning",
                "COMPLETE": "Complete",
                "ERROR": "Error — retry",
                "REVIEW": "Needs review",
                "LOCKED": "Locked",
            }
            if busy and level == self._active_scan_level:
                label = "Scanning"
            else:
                label = labels.get(state, state.title())
            self.level_state[level].set(label)

    def scan_request(self, level, resume=False):
        if self._scan_request_id is not None:
            self._set_status("A research level is already running.")
            return
        states = self.scanner_status.get("levels", {})
        active = self.scanner_status.get("active_level", LEVEL_TITLES[0][0])
        if level != active and states.get(level) != "COMPLETE":
            self._set_status(
                "Only completed levels can be refreshed out of sequence.")
            return
        if not self._transport_connected():
            self._set_status("Cannot scan: REPL transport is not connected.")
            self.logger.warning("Scan blocked for %s: no REPL transport", level)
            return
        if self.scanner_worker.status().get("state") != "RUNNING":
            self._set_status("Scanner manager is unavailable; see log/log.txt.")
            return
        options = dict(self.config.get("research", {}).get(
            "scan_options", {}))
        if resume:
            if states.get(level) == "COMPLETE":
                self._set_status(
                    "This level is complete; use Scan to refresh its data.")
                return
            if level != active:
                self._set_status(
                    "Continue is available for the first incomplete level.")
                return
            options["resume"] = True
        self._active_scan_level = level
        self.level_progress[level]["value"] = 0
        self.level_state[level].set("Starting")
        self._set_status("Starting research: %s..." % level)
        self.status_progress.start(12)
        self._refresh_level_controls()
        try:
            self._scan_request_id = self.scanner_worker.send(
                "SCAN_LEVEL", {"level": level, "options": options})
            self.logger.info("Level scan requested: %s", level)
        except Exception as exc:
            self._scan_request_id = None
            self._active_scan_level = None
            self.status_progress.stop()
            self.level_state[level].set("Error — retry")
            self._set_status("Could not start research: %s" % exc)
            self.logger.exception("Could not request level scan")
        self._refresh_level_controls()

    def _refresh_tree_scrollbars(self, event=None):
        """Recalculate the tree's scrollable area from visible rows."""
        try:
            self.tree.update_idletasks()
            viewport = max(90, self.tree.winfo_width())
            required = [viewport]
            font = self._tree_font

            def visit(parent, depth):
                for item in self.tree.get_children(parent):
                    label = self.tree.item(item, "text")
                    width = font.measure(str(label)) + 34 + depth * 20
                    if width > required[0]:
                        required[0] = width
                    if self.tree.item(item, "open"):
                        visit(item, depth + 1)

            visit("", 0)
            required = required[0]
            self._tree_content_width = required
            self.tree.column("#0", width=required, minwidth=90, stretch=False)
            self.tree.update_idletasks()
        except tk.TclError:
            pass

    def _schedule_tree_scrollbar_refresh(self, event=None):
        # TreeviewOpen/Close is raised during the state transition; refresh
        # after Tk has completed the open/close and geometry recalculation.
        self.root.after(60, self._refresh_tree_scrollbars)

    def _update_tree_content_width(self, label, depth):
        """Keep the tree column wide enough for its longest visible label."""
        needed = self._tree_font.measure(str(label)) + 28 + (depth * 20)
        if needed > self._tree_content_width:
            self._tree_content_width = needed
            self.tree.column("#0", width=self._tree_content_width,
                             minwidth=90, stretch=False)

    def load_data(self):
        self.tree.delete(*self.tree.get_children())
        self._tree_content_width = 300
        self.tree.column("#0", width=self._tree_content_width,
                         minwidth=90, stretch=False)
        self.records.clear()
        self.tree_actions.clear()
        for level, title in LEVEL_TITLES:
            node = self.tree.insert(
                "", "end", text=title, tags=("level", level))
            self._update_tree_content_width(title, 0)
            self.tree.insert(node, "end", text="Expand to view object types",
                             tags=("placeholder",))
            self._update_tree_content_width("Expand to view object types", 1)
        self.tree.update_idletasks()
        self._schedule_tree_scrollbar_refresh()
        self._set_status(
            "WOTDATA loaded. Expand a level, then an object type."
        )
        self.logger.info("WOTDATA level tree loaded")

    def _request_data(self, operation, args, callback):
        """Queue a WOTDATA request; callbacks run later on the Tk thread."""
        try:
            request_id = self.data_worker.send("CALL", {
                "operation": operation, "args": list(args), "kwargs": {}
            })
            self._data_callbacks[request_id] = callback
            return request_id
        except Exception as exc:
            callback(None, exc)
            return None

    def _poll_data_messages(self):
        try:
            for message in self.data_worker.poll():
                if message.get("kind") == "HEARTBEAT":
                    continue
                callback = self._data_callbacks.pop(message.get("id"), None)
                if callback is None:
                    continue
                payload = message.get("payload", {})
                if message.get("kind") == "RESULT":
                    callback(payload.get("result"), None)
                else:
                    callback(None, RuntimeError(
                        "%s: %s" % (payload.get("error", "WOTDATA error"),
                                    payload.get("traceback", ""))))
            if self.data_worker.status().get("state") in ("ERROR", "STOPPED"):
                if self._data_callbacks:
                    callbacks = list(self._data_callbacks.values())
                    self._data_callbacks.clear()
                    error = RuntimeError("WOTDATA manager process is unavailable")
                    for callback in callbacks:
                        callback(None, error)
        except Exception:
            self.logger.exception("Failed to poll WOTDATA process")

    def _clear_tree_loading(self, parent):
        if not self.tree.exists(parent):
            return
        for child in self.tree.get_children(parent):
            if "loading" in self.tree.item(child, "tags"):
                self.tree.delete(child)

    def _finish_level_groups(self, parent, level, groups, error):
        self._clear_tree_loading(parent)
        if error is not None:
            self.logger.error("Failed to load WOTDATA groups for %s: %s",
                              level, error)
            self.tree.insert(parent, "end",
                             text="Expand to retry loading object types",
                             tags=("placeholder",))
            self._set_status("Could not load WOTDATA groups; see log/log.txt.")
            return
        for kind in sorted(groups, key=lambda value: value.lower()):
            group_label = "%s (%s)" % (kind, groups[kind])
            group = self.tree.insert(
                parent, "end", text=group_label,
                tags=("type_group", level, kind))
            self._update_tree_content_width(group_label, 1)
            self.tree.insert(group, "end", text="Expand to view records",
                             tags=("placeholder",))
            self._update_tree_content_width("Expand to view records", 2)
        if not groups:
            self.tree.insert(parent, "end", text="No records in this level",
                             tags=("empty",))
        self._set_status("%s: %d object types." % (level, len(groups)))
        self.tree.update_idletasks()
        self._schedule_tree_scrollbar_refresh()

    def _finish_record_page(self, parent, level, kind, result, error):
        self._clear_tree_loading(parent)
        if error is not None:
            self.logger.error("Failed to load %s records in %s: %s",
                              kind, level, error)
            self.tree.insert(parent, "end", text="Expand to retry loading records",
                             tags=("placeholder",))
            self._set_status("Could not load WOTDATA records; see log/log.txt.")
            return
        records, cursor = result
        self._insert_record_page(parent, level, kind, records, cursor)
        self._set_status("%s: loaded %d %s records%s." % (
            level, len(records), kind, "; more available" if cursor else ""))
        self.tree.update_idletasks()
        self._schedule_tree_scrollbar_refresh()

    def _open_tree_branch(self, event=None):
        parent = self.tree.focus()
        if not parent:
            return
        tags = self.tree.item(parent, "tags")
        if parent in self.tree_actions:
            self._load_next_tree_page(parent)
            return
        if "level" not in tags and "type_group" not in tags:
            return
        children = self.tree.get_children(parent)
        if not children or "placeholder" not in self.tree.item(
                children[0], "tags"):
            return
        page_size = int(self.config.get("storage", {}).get("page_size", 100))
        if page_size < 1:
            self._set_status("Storage page_size must be positive.")
            return
        self.tree.delete(children[0])
        self.tree.insert(parent, "end", text="Loading...",
                         tags=("loading",))
        if "level" in tags:
            level = tags[1]
            self._request_data(
                "group_counts", [level],
                lambda result, error: self._finish_level_groups(
                    parent, level, result or {}, error))
        else:
            level, kind = tags[1], tags[2]
            self._request_data(
                "read_page_by_type_cursor", [level, kind, None, page_size],
                lambda result, error: self._finish_record_page(
                    parent, level, kind, result, error))

    def _insert_record_page(
        self, parent, level, kind, records, cursor
    ):
        """Append one page of records and an expandable continuation node."""
        for index, record in enumerate(records):
            record_id = str(record.get("id", ""))
            label = (
                record.get("name") or record.get("qualified_name")
                or record.get("module") or record.get("title")
                or record_id or "Record %d" % (index + 1)
            )
            item = self.tree.insert(
                parent, "end", text=str(label), tags=("record",)
            )
            self._update_tree_content_width(label, 2)
            self.records[item] = (level, record)

        if cursor is not None:
            more = self.tree.insert(
                parent, "end", text="Load next page...",
                tags=("next_page",)
            )
            self.tree.insert(
                more, "end", text="Open to load the next page",
                tags=("placeholder",)
            )
            self.tree_actions[more] = {
                "level": level,
                "kind": kind,
                "cursor": cursor,
            }
            self._update_tree_content_width("Load next page...", 2)
        elif not records and not self.tree.get_children(parent):
            self.tree.insert(
                parent, "end", text="No records", tags=("empty",)
            )

    def _load_next_tree_page(self, action_node):
        """Load the next WOTDATA page asynchronously without blocking Tk."""
        action = self.tree_actions.pop(action_node, None)
        if action is None:
            return
        parent = self.tree.parent(action_node)
        page_size = int(self.config.get("storage", {}).get("page_size", 100))
        if page_size < 1:
            self._set_status("Storage page_size must be positive.")
            self.tree_actions[action_node] = action
            return
        self.tree.item(action_node, text="Loading next page...")
        self._request_data(
            "read_page_by_type_cursor",
            [action["level"], action["kind"], action["cursor"], page_size],
            lambda result, error: self._finish_next_tree_page(
                action_node, parent, action, result, error))

    def _finish_next_tree_page(self, action_node, parent, action, result, error):
        if self.tree.exists(action_node):
            self.tree.delete(action_node)
        if error is not None:
            self.logger.error("Failed to load next WOTDATA page: %s", error)
            retry = self.tree.insert(
                parent, "end", text="Retry loading next page",
                tags=("next_page",))
            self.tree.insert(retry, "end", text="Open to retry",
                             tags=("placeholder",))
            self.tree_actions[retry] = action
            self._set_status("Could not load next page; see log/log.txt.")
            return
        records, cursor = result
        self._insert_record_page(
            parent, action["level"], action["kind"], records, cursor)
        self._set_status("%s: loaded another %d %s records%s." % (
            action["level"], len(records), action["kind"],
            "; more available" if cursor else ""))
        self.tree.update_idletasks()
        self._schedule_tree_scrollbar_refresh()

    def select_record(self, event=None):
        selection = self.tree.selection()
        if not selection:
            return
        node = selection[0]
        if node not in self.records:
            self.selected_record_id = None
            self.apply_button.configure(state="disabled")
            self.description_hint.set(
                "Select a record to edit its description."
            )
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
        root = self.description_path.parent
        candidates = []
        if self.description_path.exists():
            candidates.append(self.description_path)
        numbered = []
        for path in root.glob("descriptions*.json"):
            suffix = path.stem[len("descriptions"):]
            if suffix.isdigit():
                numbered.append((int(suffix), path))
        candidates.extend(path for _, path in sorted(numbered))

        for path in candidates:
            try:
                loaded = json.loads(path.read_text(encoding="utf-8"))
                if isinstance(loaded, dict):
                    self.descriptions.update(loaded)
            except Exception:
                self.logger.exception(
                    "Could not load descriptions file %s", path.name
                )

    def _save_descriptions(self):
        """Write descriptions into sequential JSON files below 99 MB."""
        root = self.description_path.parent
        targets = []
        temporary = []
        fragments = []
        current_size = 3
        try:
            def flush_chunk():
                index = len(targets) + 1
                payload = "{" + ",".join(fragments) + "}\n"
                target = root / ("descriptions%d.json" % index)
                temp = root / ("descriptions%d.tmp.json" % index)
                if len(payload.encode("utf-8")) > MAX_WOTDATA_FILE_BYTES:
                    raise ValueError(
                        "A descriptions shard exceeds the 99 MB file limit."
                    )
                with temp.open("wb") as stream:
                    stream.write(payload.encode("utf-8"))
                    stream.flush()
                targets.append(target)
                temporary.append(temp)

            for key, value in sorted(
                self.descriptions.items(), key=lambda item: str(item[0])
            ):
                fragment = "%s:%s" % (
                    json.dumps(str(key), ensure_ascii=False),
                    json.dumps(value, ensure_ascii=False),
                )
                fragment_size = len(fragment.encode("utf-8"))
                extra_size = fragment_size + (1 if fragments else 0)
                if current_size + extra_size > MAX_WOTDATA_FILE_BYTES:
                    if not fragments:
                        raise ValueError(
                            "One description exceeds the 99 MB file limit."
                        )
                    flush_chunk()
                    fragments = []
                    current_size = 3
                    extra_size = fragment_size
                if current_size + extra_size > MAX_WOTDATA_FILE_BYTES:
                    raise ValueError(
                        "One description exceeds the 99 MB file limit."
                    )
                fragments.append(fragment)
                current_size += extra_size

            if fragments or not targets:
                flush_chunk()

            for temp, target in zip(temporary, targets):
                temp.replace(target)

            for path in root.glob("descriptions*.json"):
                if path == self.description_path:
                    path.unlink()
                    continue
                suffix = path.stem[len("descriptions"):]
                if suffix.isdigit() and int(suffix) > len(targets):
                    path.unlink()
        except Exception:
            for path in temporary:
                if path.exists():
                    path.unlink()
            raise

    def apply_description(self):
        record_id = self.selected_record_id
        if not record_id:
            return
        self.descriptions[record_id] = self.description.get(
            "1.0", "end-1c")
        try:
            self._save_descriptions()
            self.logger.info("Description saved for record %s", record_id)
            self.description_hint.set("Saved for ID: " + record_id)
            self._set_status("Description saved.")
        except Exception:
            self.logger.exception(
                "Could not save description for %s", record_id
            )
            self._set_status("Description save failed; see log/log.txt.")
            messagebox.showerror(
                "Save error", "Could not save Description. See log/log.txt.")


def main():
    config, logger, data = bootstrap()
    root = tk.Tk()
    app = App(root, config, logger, data)
    app.root.after(100, app._poll_scanner_messages)
    root.mainloop()


if __name__ == "__main__":
    main()
