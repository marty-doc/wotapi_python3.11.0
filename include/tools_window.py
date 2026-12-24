"""Standalone GUI for PackedSection decoding and Python bytecode decompilation."""
import queue
import threading
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from .resource_workspace import decode_packed_resource, decompile_pyc_resource


class ToolsWindow:
    """Run resource transformations independently from Client res browser."""

    def __init__(self, parent, initial_folder):
        self.parent = parent
        self.folder = Path(initial_folder).resolve()
        self.queue = queue.Queue()
        self.worker = None
        self.window = tk.Toplevel(parent)
        self.window.title("Tools — resource decoding and decompilation")
        self.window.geometry("760x390")
        self.window.minsize(620, 330)
        self.window.transient(parent)
        self._build()

    def _build(self):
        outer = ttk.Frame(self.window, padding=12)
        outer.pack(fill="both", expand=True)

        ttk.Label(outer, text="Target folder").pack(anchor="w")
        row = ttk.Frame(outer)
        row.pack(fill="x", pady=(4, 12))
        self.folder_var = tk.StringVar(value=str(self.folder))
        ttk.Entry(row, textvariable=self.folder_var).pack(
            side="left", fill="x", expand=True)
        ttk.Button(row, text="Browse...", command=self._browse).pack(
            side="left", padx=(6, 0))

        actions = ttk.LabelFrame(outer, text="Processing", padding=10)
        actions.pack(fill="x")
        self.pyc_button = ttk.Button(
            actions, text="Uncompile .pyc folder",
            command=lambda: self._start(".pyc"))
        self.pyc_button.pack(fill="x", pady=4)
        self.xml_button = ttk.Button(
            actions, text="Uncompile .xml folder",
            command=lambda: self._start(".xml"))
        self.xml_button.pack(fill="x", pady=4)

        self.progress = ttk.Progressbar(outer, mode="determinate", maximum=100)
        self.progress.pack(fill="x", pady=(12, 5))
        self.status_var = tk.StringVar(value="Choose a folder and processing action.")
        ttk.Label(outer, textvariable=self.status_var, anchor="w").pack(fill="x")

        log_frame = ttk.LabelFrame(outer, text="Results", padding=6)
        log_frame.pack(fill="both", expand=True, pady=(10, 0))
        self.log = tk.Text(log_frame, height=7, wrap="word", state="disabled")
        scroll = ttk.Scrollbar(log_frame, orient="vertical", command=self.log.yview)
        self.log.configure(yscrollcommand=scroll.set)
        self.log.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

    def _browse(self):
        selected = filedialog.askdirectory(
            parent=self.window, title="Select folder to process",
            initialdir=self.folder_var.get() or str(Path.home()))
        if selected:
            self.folder_var.set(selected)

    def _append(self, message):
        self.log.configure(state="normal")
        self.log.insert("end", str(message) + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def _start(self, extension):
        if self.worker is not None and self.worker.is_alive():
            return
        root = Path(self.folder_var.get().strip()).expanduser()
        if not root.is_dir():
            messagebox.showerror("Tools", "Select an existing folder.",
                                 parent=self.window)
            return
        files = sorted(
            (path for path in root.rglob("*")
             if path.is_file() and path.suffix.lower() == extension),
            key=lambda path: str(path).lower())
        if not files:
            messagebox.showinfo("Tools", "No %s files found." % extension,
                                parent=self.window)
            return

        self.pyc_button.configure(state="disabled")
        self.xml_button.configure(state="disabled")
        self.progress.configure(maximum=len(files), value=0)
        self.status_var.set("Processing %d %s files..." % (len(files), extension))
        self._append("Started %s batch: %d files in %s" %
                     (extension, len(files), root))

        def run():
            succeeded = 0
            skipped = 0
            errors = 0
            for index, path in enumerate(files, 1):
                try:
                    if extension == ".pyc":
                        result = decompile_pyc_resource(path, root, overwrite=True)
                        success = bool(result.get("decompiled"))
                        description = "decompiled" if success else result.get(
                            "reason", "skipped")
                    else:
                        result = decode_packed_resource(path, root, overwrite=True)
                        success = bool(result.get("decoded"))
                        description = "decoded" if success else result.get(
                            "reason", "not_packed_section")
                    if success:
                        succeeded += 1
                    else:
                        skipped += 1
                    self.queue.put(("item", index, len(files),
                                    "%s: %s" % (path.relative_to(root), description)))
                except Exception as exc:
                    errors += 1
                    self.queue.put(("item", index, len(files),
                                    "%s: ERROR: %s" %
                                    (path.relative_to(root), exc)))
            self.queue.put(("done", succeeded, skipped, errors, len(files), extension))

        self.worker = threading.Thread(
            target=run, name="tools-%s" % extension[1:], daemon=True)
        self.worker.start()
        self.window.after(100, self._poll)

    def _poll(self):
        done = False
        while True:
            try:
                item = self.queue.get_nowait()
            except queue.Empty:
                break
            if item[0] == "item":
                _, current, total, message = item
                self.progress.configure(value=current)
                self.status_var.set("Processed %d/%d" % (current, total))
                self._append(message)
            elif item[0] == "done":
                _, succeeded, skipped, errors, total, extension = item
                done = True
                self.pyc_button.configure(state="normal")
                self.xml_button.configure(state="normal")
                self.status_var.set(
                    "Finished %s: success %d, skipped %d, errors %d." %
                    (extension, succeeded, skipped, errors))
                self._append(
                    "Finished: %d total; success %d; skipped %d; errors %d." %
                    (total, succeeded, skipped, errors))
        if not done and self.worker is not None and self.worker.is_alive():
            self.window.after(100, self._poll)
        elif not done:
            self.pyc_button.configure(state="normal")
            self.xml_button.configure(state="normal")
