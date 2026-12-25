"""Standalone GUI for PackedSection decoding and Python bytecode decompilation."""
import queue
import threading
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from .resource_workspace import (
    decode_packed_resource, decompile_pyc_resource, encode_packed_resource,
    export_packed_metadata_resource, encode_packed_metadata_resource)


class ToolsWindow:
    """Run resource transformations independently from Client res browser."""

    def __init__(self, parent, initial_folder):
        self.parent = parent
        self.folder = Path(initial_folder).resolve()
        self.queue = queue.Queue()
        self.worker = None
        # Keep the log in this window and in memory until explicitly saved.
        self.log_lines = []
        self.window = tk.Toplevel(parent)
        self.window.title("Tools — resource decoding and decompilation")
        self.window.geometry("780x430")
        self.window.minsize(640, 360)
        self.window.transient(parent)
        self.window.protocol("WM_DELETE_WINDOW", self._close)
        self._build()

    def _build(self):
        outer = ttk.Frame(self.window, padding=12)
        outer.pack(fill="both", expand=True)

        ttk.Label(outer, text="Target folder (including all subfolders)").pack(
            anchor="w")
        row = ttk.Frame(outer)
        row.pack(fill="x", pady=(4, 12))
        self.folder_var = tk.StringVar(value=str(self.folder))
        self.folder_entry = ttk.Entry(row, textvariable=self.folder_var)
        self.folder_entry.pack(side="left", fill="x", expand=True)
        self.browse_button = ttk.Button(
            row, text="Browse...", command=self._browse)
        self.browse_button.pack(side="left", padx=(6, 0))

        actions = ttk.LabelFrame(outer, text="File operations", padding=10)
        actions.pack(fill="x")
        self.pyc_button = ttk.Button(
            actions, text="Uncompile .pyc to .py",
            command=lambda: self._start(".pyc"))
        self.pyc_button.pack(fill="x", pady=4)
        self.xml_button = ttk.Button(
            actions, text="Decode .xml",
            command=lambda: self._start(".xml"))
        self.xml_button.pack(fill="x", pady=4)
        self.model_button = ttk.Button(
            actions, text="Decode .model",
            command=lambda: self._start(".model"))
        self.model_button.pack(fill="x", pady=4)
        self.visual_button = ttk.Button(
            actions, text="Decode .visual",
            command=lambda: self._start(".visual"))
        self.visual_button.pack(fill="x", pady=4)
        self.visual_processed_button = ttk.Button(
            actions, text="Decode .visual_processed",
            command=lambda: self._start(".visual_processed"))
        self.visual_processed_button.pack(fill="x", pady=4)
        self.encode_button = ttk.Button(
            actions, text="Encode XML as .packed files (keep original)",
            command=lambda: self._start(".xml", "encode"))
        self.encode_button.pack(fill="x", pady=4)
        self.metadata_button = ttk.Button(
            actions, text="Export exact PackedSection metadata (.packed.json)",
            command=lambda: self._start(".xml", "metadata"))
        self.metadata_button.pack(fill="x", pady=4)
        self.repack_button = ttk.Button(
            actions, text="Repack from exact metadata (.packed.json)",
            command=lambda: self._start(".packed.json", "repack"))
        self.repack_button.pack(fill="x", pady=4)

        self.progress = ttk.Progressbar(outer, mode="determinate", maximum=100)
        self.progress.pack(fill="x", pady=(12, 5))
        self.status_var = tk.StringVar(
            value="Choose a folder and an operation. Subfolders are included.")
        ttk.Label(outer, textvariable=self.status_var, anchor="w").pack(fill="x")

        log_frame = ttk.LabelFrame(outer, text="Progress and results", padding=6)
        log_frame.pack(fill="both", expand=True, pady=(10, 0))
        self.log = tk.Text(log_frame, height=8, wrap="word", state="disabled")
        scroll = ttk.Scrollbar(log_frame, orient="vertical", command=self.log.yview)
        self.log.configure(yscrollcommand=scroll.set)
        self.log.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        log_actions = ttk.Frame(outer)
        log_actions.pack(fill="x", pady=(6, 0))
        self.save_log_button = ttk.Button(
            log_actions, text="Save log.txt", command=self._save_log)
        self.save_log_button.pack(side="right")

    def _close(self):
        # A running worker only communicates through its queue; it never touches
        # Tk widgets. It is therefore safe to close this window during a batch.
        self.window.destroy()

    def _browse(self):
        selected = filedialog.askdirectory(
            parent=self.window, title="Select folder to process",
            initialdir=self.folder_var.get() or str(Path.home()))
        if selected:
            self.folder_var.set(selected)

    def _append(self, message):
        # Keep the complete log only in this window's in-memory session.
        # No log file is created unless the user presses Save log.txt.
        line = str(message)
        self.log_lines.append(line)
        self.log.configure(state="normal")
        self.log.insert("end", line + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def _save_log(self):
        """Save the in-memory GUI log only when explicitly requested."""
        if not self.log_lines:
            messagebox.showinfo(
                "Save log.txt", "The log is empty.", parent=self.window)
            return
        destination = filedialog.asksaveasfilename(
            parent=self.window,
            title="Save Tools log",
            defaultextension=".txt",
            initialfile="log.txt",
            filetypes=(("Text files", "*.txt"), ("All files", "*.*")))
        if not destination:
            return
        try:
            with open(destination, "w", encoding="utf-8", newline="") as stream:
                stream.write("\n".join(self.log_lines) + "\n")
        except (IOError, OSError) as exc:
            messagebox.showerror(
                "Save log.txt", "Could not save log: %s" % exc,
                parent=self.window)
            return
        messagebox.showinfo(
            "Save log.txt", "Log saved to:\\n%s" % destination,
            parent=self.window)

    def _set_busy(self, busy):
        state = "disabled" if busy else "normal"
        self.pyc_button.configure(state=state)
        self.xml_button.configure(state=state)
        self.encode_button.configure(state=state)
        self.metadata_button.configure(state=state)
        self.repack_button.configure(state=state)
        self.model_button.configure(state=state)
        self.visual_button.configure(state=state)
        self.visual_processed_button.configure(state=state)
        self.browse_button.configure(state=state)
        self.folder_entry.configure(state=state)

    def _start(self, extension, operation=None):
        if operation is None:
            operation = "decompile" if extension == ".pyc" else "decode"
        if self.worker is not None and self.worker.is_alive():
            return
        root = Path(self.folder_var.get().strip()).expanduser()
        if not root.is_dir():
            messagebox.showerror(
                "Tools", "Select an existing folder.", parent=self.window)
            return
        root = root.resolve()
        files = sorted(
            (path for path in root.rglob("*")
             if path.is_file() and (
                 path.name.lower().endswith(extension)
                 if extension == ".packed.json"
                 else path.suffix.lower() == extension)),
            key=lambda path: str(path).lower())
        if not files:
            messagebox.showinfo(
                "Tools", "No %s files found in this folder or its subfolders."
                % extension, parent=self.window)
            return

        self._set_busy(True)
        self.progress.configure(maximum=len(files), value=0)
        self.status_var.set("Found %d %s files. Starting..." %
                            (len(files), extension))
        self._append("Started %s batch: %d files under %s" %
                     (operation, len(files), root))

        def run():
            succeeded = 0
            skipped = 0
            errors = 0
            try:
                for index, path in enumerate(files, 1):
                    try:
                        if operation == "decompile":
                            result = decompile_pyc_resource(
                                path, root, overwrite=True)
                            success = bool(result.get("decompiled"))
                            description = (
                                "decompiled" if success else
                                result.get("reason", "skipped"))
                        elif operation == "encode":
                            destination = path.with_name(path.name + ".packed")
                            result = encode_packed_resource(
                                path, destination, overwrite=True)
                            success = bool(result.get("encoded"))
                            description = (
                                "encoded -> %s" % destination.relative_to(root)
                                if success else result.get("reason", "skipped"))
                        elif operation == "metadata":
                            destination = path.with_name(
                                path.name + ".packed.json")
                            result = export_packed_metadata_resource(
                                path, destination, overwrite=True)
                            success = bool(result.get("exported"))
                            description = "metadata -> %s" % (
                                destination.relative_to(root))
                        elif operation == "repack":
                            destination = path.with_name(
                                path.name[:-len(".packed.json")])
                            result = encode_packed_metadata_resource(
                                path, destination, overwrite=True)
                            success = bool(result.get("encoded"))
                            description = "repacked -> %s" % (
                                destination.relative_to(root))
                        else:
                            result = decode_packed_resource(
                                path, root, overwrite=True)
                            success = bool(result.get("decoded"))
                            description = (
                                "decoded" if success else
                                result.get("reason", "not_packed_section"))
                            if result.get("manifest_warning"):
                                description += "; manifest warning: %s" % (
                                    result["manifest_warning"])
                        if success:
                            succeeded += 1
                        else:
                            skipped += 1
                        message = "%s: %s" % (
                            path.relative_to(root), description)
                    except Exception as exc:
                        errors += 1
                        message = "%s: ERROR: %s" % (
                            path.relative_to(root), exc)
                    self.queue.put(("item", index, len(files), message))
            finally:
                self.queue.put((
                    "done", succeeded, skipped, errors, len(files), operation))

        self.worker = threading.Thread(
            target=run, name="tools-%s" % operation, daemon=True)
        try:
            self.worker.start()
        except Exception as exc:
            self._set_busy(False)
            self.status_var.set("Could not start processing.")
            self._append("ERROR starting worker: %s" % exc)
            messagebox.showerror("Tools", str(exc), parent=self.window)
            return
        self.window.after(100, self._poll)

    def _poll(self):
        if not self.window.winfo_exists():
            return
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
                _, succeeded, skipped, errors, total, operation = item
                done = True
                self._set_busy(False)
                self.status_var.set(
                    "Finished %s: success %d, skipped %d, errors %d." %
                    (operation, succeeded, skipped, errors))
                self._append(
                    "Finished: %d total; success %d; skipped %d; errors %d." %
                    (total, succeeded, skipped, errors))
        # Keep polling until the worker's explicit completion record arrives.
        # The thread may have exited just before its final queue item is read.
        if not done:
            self.window.after(100, self._poll)
