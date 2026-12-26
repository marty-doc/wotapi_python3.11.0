"""Standalone GUI for recursive resource decoding and Python decompilation."""
import queue
import threading
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from .resource_workspace import decode_packed_resource, decompile_pyc_resource


DEFAULT_PACKED_EXTENSIONS = (".xml", ".def", ".model", ".visual", ".visual_processed")


def normalize_packed_extensions(configured=None):
    """Normalize the configured PackedSection extension allowlist."""
    if configured is None:
        configured = DEFAULT_PACKED_EXTENSIONS
    if isinstance(configured, str):
        configured = (configured,)
    try:
        values = {
            str(ext).strip().lower()
            if str(ext).strip().startswith(".")
            else "." + str(ext).strip().lower()
            for ext in configured if str(ext).strip()
        }
    except TypeError:
        values = set(DEFAULT_PACKED_EXTENSIONS)
    return tuple(sorted(values))


def collect_resource_files(selected_path, recursive=True):
    """Return a stable, case-insensitively sorted list of selected files."""
    selected_path = Path(selected_path).expanduser().resolve()
    if recursive:
        if not selected_path.is_dir():
            raise ValueError("Select an existing folder.")
        return sorted(
            (path for path in selected_path.rglob("*") if path.is_file()),
            key=lambda path: str(path).lower())
    if not selected_path.is_file():
        raise ValueError("Select an existing file.")
    return [selected_path]


def process_resource_batch(files, root, operation, packed_extensions,
                           on_item=None):
    """Process a batch independently of Tk so its behavior is testable."""
    root = Path(root).resolve()
    extensions = set(packed_extensions)
    if operation not in ("decode", "decompile"):
        raise ValueError("Unsupported Tools operation: %s" % operation)

    succeeded = skipped = errors = 0
    total = len(files)
    for index, path in enumerate(files, 1):
        path = Path(path)
        try:
            if operation == "decompile":
                if path.suffix.lower() != ".pyc":
                    skipped += 1
                    description = "skipped: unsupported extension"
                else:
                    result = decompile_pyc_resource(path, root, overwrite=True)
                    if result.get("decompiled"):
                        succeeded += 1
                        description = "decompiled -> %s" % result.get("path")
                    else:
                        skipped += 1
                        description = result.get("reason", "skipped")
            elif path.suffix.lower() not in extensions:
                skipped += 1
                description = "skipped: extension not in settings"
            else:
                result = decode_packed_resource(path, root, overwrite=True)
                if result.get("decoded"):
                    succeeded += 1
                    description = "decoded -> %s" % result.get("path")
                else:
                    skipped += 1
                    description = result.get("reason", "not_packed_section")
                if result.get("manifest_warning"):
                    description += "; manifest warning: %s" % (
                        result["manifest_warning"])
            try:
                relative = path.relative_to(root)
            except ValueError:
                relative = path
            message = "%s: %s" % (relative, description)
        except Exception as exc:
            errors += 1
            try:
                relative = path.relative_to(root)
            except ValueError:
                relative = path
            message = "%s: ERROR: %s" % (relative, exc)
        if on_item is not None:
            on_item(index, total, message)

    return {
        "succeeded": succeeded,
        "skipped": skipped,
        "errors": errors,
        "total": total,
    }


class ToolsWindow:
    """Run folder-wide or single-file resource transformations."""

    def __init__(self, parent, initial_folder, config=None):
        self.parent = parent
        self.folder = Path(initial_folder).resolve()
        tools_config = (config or {}).get("tools", {})
        configured = tools_config.get("packed_section_extensions", DEFAULT_PACKED_EXTENSIONS)
        self.packed_extensions = normalize_packed_extensions(configured)
        self.queue = queue.Queue()
        self.worker = None
        self.log_lines = []
        self.window = tk.Toplevel(parent)
        self.window.title("Tools — resource decoding and decompilation")
        self.window.geometry("800x560")
        self.window.minsize(680, 480)
        self.window.transient(parent)
        self.window.protocol("WM_DELETE_WINDOW", self._close)
        self._build()

    def _build(self):
        outer = ttk.Frame(self.window, padding=12)
        outer.pack(fill="both", expand=True)

        actions = ttk.LabelFrame(outer, text="File operations", padding=10)
        actions.pack(fill="x")

        self.pyc_folder_button = ttk.Button(
            actions, text="Uncompile .pyc to .py Folder",
            command=lambda: self._choose_folder("decompile"))
        self.pyc_folder_button.pack(fill="x", pady=4)

        self.pyc_file_button = ttk.Button(
            actions, text="Uncompile .pyc to .py File",
            command=lambda: self._choose_file("decompile"))
        self.pyc_file_button.pack(fill="x", pady=4)

        self.decode_folder_button = ttk.Button(
            actions, text="Decode PackedSection Folder",
            command=lambda: self._choose_folder("decode"))
        self.decode_folder_button.pack(fill="x", pady=4)

        self.decode_file_button = ttk.Button(
            actions, text="Decode PackedSection File",
            command=lambda: self._choose_file("decode"))
        self.decode_file_button.pack(fill="x", pady=4)

        self.model_viewer_button = ttk.Button(
            actions, text="Open Model Viewer / Editor",
            command=self._open_model_viewer)
        self.model_viewer_button.pack(fill="x", pady=(10, 4))

        self.progress = ttk.Progressbar(outer, mode="determinate", maximum=100)
        self.progress.pack(fill="x", pady=(12, 5))
        self.status_var = tk.StringVar(
            value="Choose a folder or an individual file to process.")
        ttk.Label(outer, textvariable=self.status_var, anchor="w").pack(fill="x")

        log_frame = ttk.LabelFrame(outer, text="Progress and results", padding=6)
        log_frame.pack(fill="both", expand=True, pady=(10, 0))
        self.log = tk.Text(log_frame, height=8, wrap="word", state="disabled")
        scroll = ttk.Scrollbar(
            log_frame, orient="vertical", command=self.log.yview)
        self.log.configure(yscrollcommand=scroll.set)
        self.log.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        log_actions = ttk.Frame(outer)
        log_actions.pack(fill="x", pady=(6, 0))
        self.save_log_button = ttk.Button(
            log_actions, text="Save log.txt", command=self._save_log)
        self.save_log_button.pack(side="right")

    def _open_model_viewer(self):
        current = getattr(self, "model_viewer", None)
        if current is not None:
            try:
                if current.window.winfo_exists():
                    current.window.deiconify()
                    current.window.lift()
                    current.window.focus_force()
                    return
            except Exception:
                pass
        selected = filedialog.askopenfilename(
            parent=self.window, title="Open local WoT .model resource",
            initialdir=str(self.folder),
            filetypes=(("WoT model resources", "*.model"),
                       ("All files", "*.*")))
        if not selected:
            return
        try:
            from .model_viewer_window import ModelViewerWindow
            self.model_viewer = ModelViewerWindow(
                self.window, selected, self.folder)
        except Exception as exc:
            messagebox.showerror(
                "Model Viewer / Editor",
                "Could not open the model resource set:\n%s" % exc,
                parent=self.window)

    def _close(self):
        self.window.destroy()

    def _append(self, message):
        line = str(message)
        self.log_lines.append(line)
        self.log.configure(state="normal")
        self.log.insert("end", line + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def _save_log(self):
        if not self.log_lines:
            messagebox.showinfo(
                "Save log.txt", "The log is empty.", parent=self.window)
            return
        destination = filedialog.asksaveasfilename(
            parent=self.window, title="Save Tools log",
            defaultextension=".txt", initialfile="log.txt",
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
            "Save log.txt", "Log saved to:\n%s" % destination,
            parent=self.window)

    def _set_busy(self, busy):
        state = "disabled" if busy else "normal"
        for button in (
            self.pyc_folder_button, self.pyc_file_button,
            self.decode_folder_button, self.decode_file_button,
            self.model_viewer_button
        ):
            button.configure(state=state)

    def _choose_folder(self, operation):
        if self._is_busy():
            return
        selected = filedialog.askdirectory(
            parent=self.window,
            title=("Select folder containing .pyc files" if operation == "decompile"
                   else "Select folder containing PackedSection resources"),
            initialdir=str(self.folder if self.folder.is_dir() else self.folder.parent))
        if selected:
            self._start(operation, Path(selected), recursive=True)

    def _choose_file(self, operation):
        if self._is_busy():
            return
        if operation == "decompile":
            filetypes = (("Python bytecode", "*.pyc"), ("All files", "*.*"))
            title = "Select one .pyc file to decompile"
        else:
            patterns = " ".join("*" + ext for ext in self.packed_extensions)
            filetypes = (("Configured PackedSection extensions", patterns), ("All files", "*.*"))
            title = "Select one PackedSection resource to decode"
        selected = filedialog.askopenfilename(
            parent=self.window, title=title,
            initialdir=str(self.folder if self.folder.is_dir() else self.folder.parent),
            filetypes=filetypes)
        if selected:
            self._start(operation, Path(selected), recursive=False)

    def _is_busy(self):
        return self.worker is not None and self.worker.is_alive()

    def _start(self, operation, selected_path, recursive):
        if self._is_busy():
            return
        selected_path = selected_path.expanduser().resolve()
        try:
            files = collect_resource_files(selected_path, recursive=recursive)
        except ValueError as exc:
            messagebox.showerror("Tools", str(exc), parent=self.window)
            return
        root = selected_path if recursive else selected_path.parent

        if not files:
            description = ".pyc" if operation == "decompile" else (
                ", ".join(self.packed_extensions))
            messagebox.showinfo(
                "Tools", "No supported files found (%s)." % description,
                parent=self.window)
            return

        self._set_busy(True)
        self.progress.configure(maximum=len(files), value=0)
        mode = "folder" if recursive else "single file"
        self.status_var.set("Found %d file(s). Starting..." % len(files))
        self._append(
            "Started %s %s: %d file(s) under %s" %
            (operation, mode, len(files), root))
        self._append(
            "PackedSection extension allowlist: %s" %
            (", ".join(self.packed_extensions) or "(empty)"))

        def run():
            try:
                summary = process_resource_batch(
                    files, root, operation, self.packed_extensions,
                    on_item=lambda index, total, message: self.queue.put(
                        ("item", index, total, message)))
            except Exception as exc:
                self.queue.put(("fatal", str(exc)))
                summary = {
                    "succeeded": 0, "skipped": 0, "errors": len(files),
                    "total": len(files),
                }
            finally:
                self.queue.put((
                    "done", summary["succeeded"], summary["skipped"],
                    summary["errors"], summary["total"], operation))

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
            elif item[0] == "fatal":
                self._append("ERROR in batch worker: %s" % item[1])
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
        if not done:
            self.window.after(100, self._poll)
