"""Deep inventory of a WoT client and a unified virtual browser for .pkg files.

The inventory is a JSONL snapshot stored in project res/. Package contents are
indexed directly from ZIP central directories; packages are never bulk-extracted.
"""
import json
import os
import queue
import threading
import time
import zipfile
from collections import Counter
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from .resource_workspace import (
    _safe_relative_path, install_package_member,
    decode_packed_resource, decompile_pyc_resource,
)

INVENTORY_NAME = "client_inventory.jsonl"


def _extension(name):
    return Path(name).suffix.lower() or "[no extension]"


def _inside(root, path):
    try:
        Path(path).resolve().relative_to(Path(root).resolve())
        return True
    except ValueError:
        return False


def _json_line(stream, value):
    stream.write(json.dumps(value, ensure_ascii=False, sort_keys=True) + "\n")


def build_client_inventory(client_root, inventory_path, progress=None,
                           max_entries=2000000):
    """Inventory normal client files/directories and every readable .pkg member.

    The destination is replaced atomically only after the complete scan. Any
    unsupported package is recorded in the map; it does not stop other scans.
    """
    root = Path(client_root).expanduser().resolve()
    destination = Path(inventory_path).resolve()
    if not root.is_dir():
        raise ValueError("Client root is not an existing directory: %s" % root)
    if _inside(root, destination):
        raise ValueError("Inventory output must not be written inside the game client")
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_name(destination.name + ".tmp")

    extensions = Counter()
    package_extensions = Counter()
    totals = Counter()
    package_rows = []
    errors = []
    emitted = 0
    regular_files = []
    started = time.time()

    def report(message):
        if progress:
            progress(message)

    try:
        with temporary.open("w", encoding="utf-8", newline="\n") as stream:
            _json_line(stream, {
                "record_type": "meta",
                "schema_version": 2,
                "client_root": str(root),
                "created_at": int(started),
                "inventory_file": INVENTORY_NAME,
                "package_format": "ZIP_STORED",
                "package_scan": "recursive",
            })

            def emit(row):
                nonlocal emitted
                emitted += 1
                if emitted > int(max_entries):
                    raise RuntimeError(
                        "Inventory entry limit exceeded (%d); no partial map was published."
                        % int(max_entries))
                _json_line(stream, row)

            stack = [root]
            while stack:
                directory = stack.pop()
                try:
                    with os.scandir(str(directory)) as iterator:
                        children = sorted(
                            list(iterator), key=lambda item: item.name.lower())
                except OSError as exc:
                    errors.append({"path": str(directory), "error": str(exc)})
                    continue

                subdirectories = []
                for item in children:
                    try:
                        if item.is_symlink():
                            continue
                        path = Path(item.path)
                        relative = path.relative_to(root).as_posix()
                        if item.is_dir(follow_symlinks=False):
                            totals["client_directories"] += 1
                            emit({
                                "record_type": "entry",
                                "kind": "client_directory",
                                "relative_path": relative,
                                "name": path.name,
                            })
                            subdirectories.append(path)
                            continue
                        if not item.is_file(follow_symlinks=False):
                            continue
                        stat = item.stat(follow_symlinks=False)
                        ext = _extension(path.name)
                        is_package = path.suffix.lower() == ".pkg"
                        row = {
                            "record_type": "entry",
                            "kind": "package" if is_package else "client_file",
                            "relative_path": relative,
                            "name": path.name,
                            "extension": ext,
                            "size": int(stat.st_size),
                            "mtime": int(stat.st_mtime),
                        }
                        emit(row)
                        extensions[ext] += 1
                        if is_package:
                            totals["packages"] += 1
                            package_rows.append((path, relative, int(stat.st_size)))
                        else:
                            totals["client_files"] += 1
                            regular_files.append({
                                "relative_path": relative,
                                "name": path.name,
                                "extension": ext,
                                "size": int(stat.st_size),
                                "category": "other",
                            })
                        if emitted % 500 == 0:
                            report("Indexed %d client entries; found %d packages."
                                   % (emitted, totals["packages"]))
                    except (OSError, ValueError) as exc:
                        errors.append({"path": item.path, "error": str(exc)})
                stack.extend(reversed(subdirectories))

            for package_number, (package_path, package_relative, package_size) in enumerate(
                    package_rows, 1):
                report("Reading package %d/%d: %s" %
                       (package_number, len(package_rows), package_relative))
                package_record = {
                    "record_type": "package_status",
                    "package_path": package_relative,
                    "size": package_size,
                    "status": "indexed",
                    "member_files": 0,
                    "member_directories": 0,
                    "error": None,
                }
                try:
                    if not zipfile.is_zipfile(str(package_path)):
                        raise ValueError("Not a ZIP-compatible package")
                    seen_paths = Counter()
                    with zipfile.ZipFile(str(package_path), "r") as archive:
                        for archive_index, info in enumerate(archive.infolist()):
                            try:
                                relative, normalized = _safe_relative_path(info.filename)
                            except ValueError as exc:
                                errors.append({
                                    "package_path": package_relative,
                                    "member_path": info.filename,
                                    "error": str(exc),
                                })
                                continue
                            if info.is_dir():
                                package_record["member_directories"] += 1
                                emit({
                                    "record_type": "entry",
                                    "kind": "package_directory",
                                    "package_path": package_relative,
                                    "member_path": normalized,
                                    "name": relative.name,
                                })
                                continue
                            if info.compress_type != zipfile.ZIP_STORED:
                                errors.append({
                                    "package_path": package_relative,
                                    "member_path": normalized,
                                    "error": "Unsupported compression; expected ZIP_STORED",
                                })
                                continue
                            seen_paths[normalized] += 1
                            ext = _extension(normalized)
                            package_record["member_files"] += 1
                            package_extensions[ext] += 1
                            totals["package_files"] += 1
                            emit({
                                "record_type": "entry",
                                "kind": "package_file",
                                "package_path": package_relative,
                                "member_path": normalized,
                                "name": relative.name,
                                "extension": ext,
                                "size": int(info.file_size),
                                "crc32": "%08x" % (info.CRC & 0xffffffff),
                                "archive_index": archive_index,
                                "duplicate_in_package": seen_paths[normalized] > 1,
                            })
                    if package_record["member_files"] == 0 and package_record[
                            "member_directories"] == 0:
                        package_record["status"] = "empty"
                except Exception as exc:
                    package_record["status"] = "unsupported"
                    package_record["error"] = "%s: %s" % (
                        type(exc).__name__, exc)
                    errors.append({
                        "package_path": package_relative,
                        "error": package_record["error"],
                    })
                _json_line(stream, package_record)

            summary = {
                "record_type": "summary",
                "complete": True,
                "client_root": str(root),
                "created_at": int(started),
                "duration_seconds": round(time.time() - started, 3),
                "entry_records": emitted,
                "totals": dict(totals),
                "package_count": len(package_rows),
                "extension_counts": dict(sorted(extensions.items())),
                "package_extension_counts": dict(sorted(package_extensions.items())),
                "error_count": len(errors),
                "errors": errors,
            }
            _json_line(stream, summary)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(str(temporary), str(destination))
    except Exception:
        try:
            temporary.unlink()
        except OSError:
            pass
        raise

    report("Inventory saved: %d files in %d packages; %d issues." %
           (totals["package_files"], totals["packages"], len(errors)))
    return {
        "summary": summary,
        "regular_files": regular_files,
        "inventory_path": str(destination),
    }


def load_client_inventory(inventory_path, expected_root=None, kinds=None):
    """Read and validate a completed JSONL inventory."""
    path = Path(inventory_path)
    if not path.is_file():
        raise FileNotFoundError("Client inventory map does not exist: %s" % path)
    meta = None
    summary = None
    entries = []
    package_status = []
    with path.open("r", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except ValueError as exc:
                raise ValueError("Invalid inventory JSONL at line %d: %s" %
                                 (line_number, exc))
            kind = row.get("record_type")
            if kind == "meta":
                meta = row
            elif kind == "entry":
                if kinds is None or row.get("kind") in kinds:
                    entries.append(row)
            elif kind == "summary":
                summary = row
            elif kind == "package_status":
                package_status.append(row)
    if not meta or not summary or not summary.get("complete"):
        raise ValueError("Inventory map is incomplete or missing its summary.")
    if expected_root:
        expected = Path(expected_root).expanduser().resolve()
        actual = Path(meta.get("client_root", "")).resolve()
        if actual != expected:
            raise ValueError("Inventory map belongs to a different client folder.")
    return {
        "meta": meta,
        "summary": summary,
        "entries": entries,
        "packages": package_status,
    }


def _package_export_member_path(package_path, member_path):
    """Map a member into shared res without package-name folders.

    Packages may repeat their own name inside a resource directory, e.g.
    scripts/advent_calendar/scripts/client/file.py. Remove package-name
    components and collapse adjacent repeated directory names.
    """
    parts = [part for part in member_path.split("/") if part]
    package_root = Path(package_path).stem.casefold()
    # "scripts" is a real resource root in scripts.pkg, not a wrapper
    # directory. Other leading package-name roots are redundant.
    if (parts and parts[0].casefold() == package_root and
            package_root != "scripts"):
        parts = parts[1:]
    if package_root == "scripts" and parts:
        parts = [parts[0]] + [
            part for part in parts[1:] if part.casefold() != package_root]
    else:
        parts = [part for part in parts if part.casefold() != package_root]
    collapsed = []
    for part in parts:
        if collapsed and collapsed[-1].casefold() == part.casefold():
            continue
        collapsed.append(part)
    return "/".join(collapsed)


def export_package_inventory_entries(client_root, res_root, entries,
                                     max_member_bytes=536870912,
                                     max_total_bytes=2147483648,
                                     after_export=None):
    """Export members one at a time and process each before starting the next."""

    root = Path(client_root).expanduser().resolve()
    destination = Path(res_root).resolve()
    selected = []
    seen_sources = set()
    targets = {}
    total_size = 0

    for entry in entries:
        if entry.get("kind") != "package_file":
            continue
        package_relative = Path(entry.get("package_path", ""))
        if package_relative.is_absolute() or ".." in package_relative.parts:
            raise ValueError("Unsafe package source path: %s" % package_relative)
        package_path = (root / package_relative).resolve()
        if not _inside(root, package_path) or not package_path.is_file():
            raise ValueError("Package source is missing or outside the client: %s"
                             % package_relative)
        member = entry.get("member_path", "")
        relative, normalized = _safe_relative_path(member)
        export_member = _package_export_member_path(package_path, normalized)
        export_relative, export_normalized = _safe_relative_path(export_member)
        key = (str(package_path), normalized, int(entry.get("archive_index", -1)))
        if key in seen_sources:
            continue
        seen_sources.add(key)
        target = (destination / export_relative).resolve()
        if not _inside(destination, target):
            raise ValueError("Export path escapes project res/: %s" % export_normalized)
        target_key = os.path.normcase(str(target))
        source_identity = (package_relative.as_posix(), normalized)
        if target_key in targets and targets[target_key] != source_identity:
            previous_package, previous_member = targets[target_key]
            raise ValueError(
                "Selected package members collide at %s (sources: %s:%s and %s:%s). "
                "Choose one source at a time." %
                (export_normalized, previous_package, previous_member,
                 package_relative.as_posix(), normalized))
        # Repeated central-directory records for the same member in one .pkg
        # are valid duplicate entries. Export them in archive order; overwrite
        # the shared destination each time so the last record wins.
        targets[target_key] = source_identity
        size = int(entry.get("size", 0))
        if size > int(max_member_bytes):
            raise ValueError("Package member exceeds size limit: %s" % normalized)
        total_size += size
        if total_size > int(max_total_bytes):
            raise ValueError("Selected files exceed the total export size limit.")
        selected.append((package_path, normalized, int(entry["archive_index"]), target,
                        export_normalized))

    results = []
    by_package = {}
    for package_path, member, index, target, export_member in selected:
        by_package.setdefault(package_path, []).append(
            (member, index, target, export_member))
    for package_path, members in by_package.items():
        with zipfile.ZipFile(str(package_path), "r") as archive:
            infos = archive.infolist()
            for member, index, target, export_member in members:
                if index < 0 or index >= len(infos):
                    raise ValueError("Package index changed; rerun Inventory: %s" %
                                     package_path.name)
                info = infos[index]
                _, actual = _safe_relative_path(info.filename)
                if actual != member or info.is_dir():
                    raise ValueError("Package contents changed; rerun Inventory: %s" %
                                     package_path.name)
                if info.compress_type != zipfile.ZIP_STORED:
                    raise ValueError("Package member is no longer ZIP_STORED: %s" %
                                     member)
                expected_entry = next((
                    row for row in entries
                    if row.get("kind") == "package_file" and
                    row.get("package_path") ==
                    package_path.relative_to(root).as_posix() and
                    row.get("member_path") == member and
                    int(row.get("archive_index", -1)) == index
                ), None)
                if (expected_entry is None or
                        int(info.file_size) != int(expected_entry.get("size", -1)) or
                        "%08x" % (info.CRC & 0xffffffff) !=
                        expected_entry.get("crc32")):
                    raise ValueError(
                        "Package member changed since Inventory; rerun Inventory: %s" %
                        member)
                with archive.open(info, "r") as source:
                    result = install_package_member(
                        destination, str(package_path), member, source,
                        overwrite=True, project_path=export_member)
                if after_export is not None:
                    try:
                        result["post_process"] = after_export(result)
                    except Exception as exc:
                        result["post_process_error"] = (
                            "%s: %s" % (type(exc).__name__, exc))
                results.append(result)
    return results


class PackageBrowserWindow:
    """Separate GUI for the merged virtual directory tree of all .pkg files."""

    def __init__(self, parent, inventory_path, client_root, res_root,
                 max_member_bytes=536870912, max_total_bytes=2147483648,
                 initial_log=None, on_status=None):
        self.parent = parent
        self.inventory_path = Path(inventory_path)
        self.client_root = Path(client_root).resolve()
        self.res_root = Path(res_root).resolve()
        self.max_member_bytes = int(max_member_bytes)
        self.max_total_bytes = int(max_total_bytes)
        self.on_status = on_status
        self.log_lines = list(initial_log or [])
        self.job_queue = queue.Queue()
        self.job_thread = None
        self.extension_vars = {}
        self.folder_nodes = {}
        self.file_nodes = {}
        self.window = tk.Toplevel(parent)
        self.window.title("Client res browser — merged .pkg resources")
        self.window.geometry("1180x780")
        self.window.minsize(900, 600)
        self.window.transient(parent)
        self._build()
        try:
            self.inventory = load_client_inventory(
                self.inventory_path, expected_root=self.client_root,
                kinds=("package_file", "package_directory"))
        except Exception as exc:
            messagebox.showerror("Client res browser", str(exc), parent=self.window)
            self.window.destroy()
            return
        self._build_virtual_tree()
        self._build_extensions()
        summary = self.inventory["summary"]
        self._log("Loaded inventory: %d package files, %d packages, %d issues." % (
            summary.get("totals", {}).get("package_files", 0),
            summary.get("package_count", 0), summary.get("error_count", 0)))
        self._set_status("Inventory loaded. Select files/folders or extensions to export.")

    def _build(self):
        outer = ttk.Frame(self.window, padding=8)
        outer.pack(fill="both", expand=True)
        top = ttk.Frame(outer)
        top.pack(fill="x", pady=(0, 6))
        ttk.Label(top, text="Unified virtual view of all package contents").pack(
            side="left")
        ttk.Label(top, text="Original .pkg files remain unchanged",
                  foreground="#47734a").pack(side="right")

        tree_frame = ttk.LabelFrame(
            outer, text="Combined directory tree", padding=5)
        tree_frame.pack(fill="both", expand=True)
        tree_frame.rowconfigure(0, weight=1)
        tree_frame.columnconfigure(0, weight=1)
        self.tree = ttk.Treeview(
            tree_frame, columns=("source", "size"), show="tree headings",
            selectmode="extended")
        self.tree.heading("#0", text="Path")
        self.tree.heading("source", text="Package source")
        self.tree.heading("size", text="Bytes")
        self.tree.column("#0", width=360, minwidth=180)
        self.tree.column("source", width=260, minwidth=140)
        self.tree.column("size", width=85, anchor="e", stretch=False)
        yscroll = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        xscroll = ttk.Scrollbar(tree_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=yscroll.set, xscrollcommand=xscroll.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        yscroll.grid(row=0, column=1, sticky="ns")
        xscroll.grid(row=1, column=0, sticky="ew")
        self.tree.bind("<<TreeviewOpen>>", self._expand_node)
        self._bind_wheel(self.tree)

        ext_frame = ttk.LabelFrame(
            outer, text="Choose file extensions to export", padding=5)
        ext_frame.pack(fill="x", pady=(6, 0))
        ext_header = ttk.Frame(ext_frame)
        ext_header.pack(fill="x")
        ttk.Label(
            ext_header,
            text="Tick one or more extensions; counts show total package files."
        ).pack(side="left")
        ttk.Button(
            ext_header, text="Select all", command=self._select_all_extensions
        ).pack(side="right")
        self.ext_canvas = tk.Canvas(
            ext_frame, highlightthickness=0, height=88)
        ext_scroll = ttk.Scrollbar(
            ext_frame, orient="vertical", command=self.ext_canvas.yview)
        self.ext_canvas.configure(yscrollcommand=ext_scroll.set)
        self.ext_canvas.pack(side="left", fill="x", expand=True)
        ext_scroll.pack(side="right", fill="y")
        self.ext_inner = ttk.Frame(self.ext_canvas)
        self.ext_canvas_window = self.ext_canvas.create_window(
            (0, 0), window=self.ext_inner, anchor="nw")
        self.ext_inner.bind("<Configure>", lambda event: self.ext_canvas.configure(
            scrollregion=self.ext_canvas.bbox("all")))
        self.ext_canvas.bind("<Configure>", lambda event: self.ext_canvas.itemconfigure(
            self.ext_canvas_window, width=event.width))
        self._bind_wheel(self.ext_canvas)

        footer = ttk.Frame(outer)
        footer.pack(fill="x", pady=(6, 4))
        self.export_button = ttk.Button(
            footer, text="Export selected to res", command=self._start_export)
        self.export_button.pack(side="right")
        ttk.Button(footer, text="Clear selection",
                   command=self._clear_selection).pack(side="right", padx=5)
        self.progress = ttk.Progressbar(outer, mode="determinate", maximum=100)
        self.progress.pack(fill="x", pady=(2, 3))
        self.status_var = tk.StringVar(value="Loading inventory...")
        ttk.Label(outer, textvariable=self.status_var, anchor="w").pack(fill="x")

        log_header = ttk.Frame(outer)
        log_header.pack(fill="x", pady=(6, 2))
        ttk.Label(log_header, text="Process log").pack(side="left")
        ttk.Button(log_header, text="Save log.txt",
                   command=self._save_log).pack(side="right")
        log_frame = ttk.Frame(outer)
        log_frame.pack(fill="both", expand=False)
        log_frame.rowconfigure(0, weight=1)
        log_frame.columnconfigure(0, weight=1)
        self.log_text = tk.Text(log_frame, height=7, wrap="word", state="disabled")
        log_scroll = ttk.Scrollbar(
            log_frame, orient="vertical", command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=log_scroll.set)
        self.log_text.grid(row=0, column=0, sticky="nsew")
        log_scroll.grid(row=0, column=1, sticky="ns")
        self._bind_wheel(self.log_text)
        for line in self.log_lines:
            self._append_log_widget(line)

    @staticmethod
    def _bind_wheel(widget):
        def wheel(event):
            if getattr(event, "num", None) == 4:
                amount = -1
            elif getattr(event, "num", None) == 5:
                amount = 1
            else:
                amount = -1 if getattr(event, "delta", 0) > 0 else 1
            widget.yview_scroll(amount, "units")
            return "break"
        widget.bind("<MouseWheel>", wheel)
        widget.bind("<Button-4>", wheel)
        widget.bind("<Button-5>", wheel)

    def _append_log_widget(self, line):
        self.log_text.configure(state="normal")
        self.log_text.insert("end", line + "\n")
        self.log_text.see("end")
        self.log_text.configure(state="disabled")

    def _log(self, message):
        line = time.strftime("%H:%M:%S") + "  " + str(message)
        self.log_lines.append(line)
        if hasattr(self, "log_text") and self.log_text.winfo_exists():
            self._append_log_widget(line)

    def _save_log(self):
        target = filedialog.asksaveasfilename(
            parent=self.window, title="Save process log",
            initialfile="log.txt", defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if not target:
            return
        Path(target).write_text("\n".join(self.log_lines) + "\n", encoding="utf-8")
        self._log("Log saved to %s" % target)

    def _set_status(self, message):
        self.status_var.set(message)
        if self.on_status:
            self.on_status(message)

    def _build_virtual_tree(self):
        root_node = {"dirs": {}, "files": []}
        for entry in self.inventory["entries"]:
            if entry.get("kind") not in ("package_file", "package_directory"):
                continue
            parts = entry.get("member_path", "").split("/")
            if not parts or not parts[0]:
                continue
            node = root_node
            folder_parts = (
                parts[:-1] if entry["kind"] == "package_file" else parts)
            for part in folder_parts:
                node = node["dirs"].setdefault(part, {"dirs": {}, "files": []})
            if entry["kind"] == "package_file":
                node["files"].append(entry)
        self.root_node = root_node
        self.root_iid = self.tree.insert(
            "", "end", text="All packages", values=("", ""), open=True)
        self.folder_nodes[self.root_iid] = root_node
        self._populate_folder(self.root_iid, root_node)

    def _populate_folder(self, iid, node):
        if self.tree.get_children(iid):
            return
        for name in sorted(node["dirs"], key=str.lower):
            child_node = node["dirs"][name]
            child = self.tree.insert(
                iid, "end", text=name + "/", values=("multiple packages", ""))
            self.folder_nodes[child] = child_node
            if child_node["dirs"] or child_node["files"]:
                self.tree.insert(child, "end", text="Loading...", values=("", ""))
        path_counts = Counter(entry.get("member_path") for entry in node["files"])
        for entry in sorted(node["files"], key=lambda row: (
                row.get("name", "").lower(),
                row.get("package_path", "").lower(),
                row.get("archive_index", 0))):
            package_name = Path(entry["package_path"]).name
            label = entry.get("name", Path(entry["member_path"]).name)
            if path_counts[entry.get("member_path")] > 1:
                label += "  [duplicate path]"
            child = self.tree.insert(
                iid, "end", text=label,
                values=(package_name, entry.get("size", 0)))
            self.file_nodes[child] = entry

    def _expand_node(self, event=None):
        iid = self.tree.focus()
        if iid not in self.folder_nodes:
            return
        children = self.tree.get_children(iid)
        if children and self.tree.item(children[0], "text") == "Loading...":
            self.tree.delete(children[0])
        self._populate_folder(iid, self.folder_nodes[iid])

    def _build_extensions(self):
        counts = self.inventory["summary"].get("package_extension_counts", {})
        for index, (extension, count) in enumerate(
                sorted(counts.items(), key=lambda pair: pair[0])):
            variable = tk.BooleanVar(value=False)
            self.extension_vars[extension] = variable
            ttk.Checkbutton(
                self.ext_inner, text="%s  (%s)" % (extension, count),
                variable=variable).grid(
                    row=index // 4, column=index % 4, sticky="w", padx=4, pady=1)
        for column in range(4):
            self.ext_inner.grid_columnconfigure(column, weight=1)
        if not counts:
            ttk.Label(self.ext_inner, text="No package files found.").pack(anchor="w")

    def _select_all_extensions(self):
        for variable in self.extension_vars.values():
            variable.set(True)

    def _clear_selection(self):
        self.tree.selection_remove(self.tree.selection())
        for variable in self.extension_vars.values():
            variable.set(False)

    def _descendant_files(self, node):
        rows = list(node["files"])
        for child in node["dirs"].values():
            rows.extend(self._descendant_files(child))
        return rows

    def _selected_entries(self):
        selected = []
        for iid in self.tree.selection():
            if iid in self.file_nodes:
                selected.append(self.file_nodes[iid])
            elif iid in self.folder_nodes:
                selected.extend(self._descendant_files(self.folder_nodes[iid]))
        selected_extensions = {
            extension for extension, variable in self.extension_vars.items()
            if variable.get()
        }
        if selected_extensions:
            if not selected:
                selected = [
                    entry for entry in self.inventory["entries"]
                    if entry.get("kind") == "package_file"
                ]
            selected = [
                entry for entry in selected
                if entry.get("extension") in selected_extensions
            ]
        elif not selected:
            raise ValueError("Select files/folders in the tree or tick file extensions.")
        unique = {}
        for entry in selected:
            key = (entry["package_path"], entry["member_path"],
                   entry["archive_index"])
            unique[key] = entry
        return list(unique.values())

    def _start_export(self):
        if self.job_thread is not None and self.job_thread.is_alive():
            return
        try:
            entries = self._selected_entries()
        except Exception as exc:
            messagebox.showinfo("Export", str(exc), parent=self.window)
            return
        if not entries:
            messagebox.showinfo("Export", "No package files selected.", parent=self.window)
            return
        self.export_button.configure(state="disabled")
        self.progress.configure(mode="indeterminate")
        self.progress.start(12)
        self._set_status("Exporting %d selected package members..." % len(entries))
        self._log("Export requested for %d package members." % len(entries))

        def worker():
            decoded = 0
            decompiled = 0
            errors = []
            processed = 0

            def process_exported(result):
                nonlocal decoded, decompiled, processed
                source = Path(result["path"])
                if source.suffix.lower() in (".pyc", ".pyo"):
                    outcome = decompile_pyc_resource(
                        source, self.res_root, overwrite=True)
                    decompiled += int(bool(outcome.get("decompiled")))
                    action = ("decompiled" if outcome.get("decompiled")
                              else "not_python_bytecode")
                else:
                    outcome = decode_packed_resource(
                        source, self.res_root, overwrite=True)
                    decoded += int(bool(outcome.get("decoded")))
                    action = ("decoded" if outcome.get("decoded")
                              else "not_packed_section")
                processed += 1
                self.job_queue.put((
                    "item", processed, len(entries), result["relative_path"],
                    action, outcome))
                return outcome

            try:
                results = export_package_inventory_entries(
                    self.client_root, self.res_root, entries,
                    self.max_member_bytes, self.max_total_bytes,
                    after_export=process_exported)
                for result in results:
                    if result.get("post_process_error"):
                        line = "%s: %s" % (
                            result["relative_path"], result["post_process_error"])
                        errors.append(line)
                        self.job_queue.put((
                            "item_error", result["relative_path"],
                            result["post_process_error"]))
                self.job_queue.put((
                    "result", results, decoded, decompiled, errors, None))
            except Exception as exc:
                self.job_queue.put((
                    "result", None, decoded, decompiled, errors, exc))

        self.job_thread = threading.Thread(
            target=worker, name="pkg-resource-export", daemon=True)
        self.job_thread.start()
        self.window.after(120, self._poll_export)

    def _poll_export(self):
        finished = False
        while True:
            try:
                item = self.job_queue.get_nowait()
            except queue.Empty:
                break
            if item[0] == "item":
                _, current, total, relative, action, outcome = item
                self._log("Exported %s; immediate processing: %s." %
                          (relative, action))
                if action == "decoded":
                    self._log("PackedSection output: %s" % outcome.get("path"))
                elif action == "decompiled":
                    self._log("Python source: %s; Python 2 compatible: %s" %
                              (outcome.get("path"),
                               outcome.get("python27_compatible")))
                self.progress.stop()
                self.progress.configure(mode="determinate", maximum=max(1, total),
                                         value=current)
                self._set_status(
                    "Exported and processed %d/%d: %s" %
                    (current, total, relative))
            elif item[0] == "item_error":
                _, relative, error_text = item
                self._log("Post-processing warning for %s: %s" %
                          (relative, error_text))
            elif item[0] == "result":
                finished = True
                _, results, decoded, decompiled, errors, error = item
                self.progress.stop()
                self.progress.configure(mode="determinate", value=0)
                self.export_button.configure(state="normal")
                if error:
                    self._log("Export stopped: %s" % error)
                    self._set_status("Export stopped: %s" % error)
                    messagebox.showerror("Export stopped", str(error),
                                         parent=self.window)
                    return
                self._log(
                    "Exported %d files; PackedSection decoded: %d; "
                    "Python bytecode decompiled: %d; warnings: %d." %
                    (len(results), decoded, decompiled, len(errors)))
                self._set_status(
                    "Export complete: %d files; decoded %d; decompiled %d; "
                    "warnings %d." %
                    (len(results), decoded, decompiled, len(errors)))
                messagebox.showinfo(
                    "Export complete",
                    "Exported %d files to project res/.\\n"
                    "PackedSection decoded: %d\\n"
                    "Python bytecode decompiled: %d\\nWarnings: %d\\n"
                    "Original client packages were not modified." %
                    (len(results), decoded, decompiled, len(errors)),
                    parent=self.window)
        if not finished and self.job_thread is not None and self.job_thread.is_alive():
            self.window.after(120, self._poll_export)
        elif not finished:
            self.export_button.configure(state="normal")
