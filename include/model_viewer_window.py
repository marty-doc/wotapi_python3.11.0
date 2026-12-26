"""Standalone 3D inspection and vertex-editing window for local WoT model sets.

The viewport is dependency-free (Tk Canvas software projection).  It is a
preview/editor for decoded geometry, not a replacement for the WoT renderer:
game shaders, DDS sampling and engine-specific skinning are not emulated.
"""
from __future__ import annotations

import math
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from .model_resource_set import ModelResourceSet


def _sub(a, b):
    return [a[i] - b[i] for i in range(3)]


def _dot(a, b):
    return sum(a[i] * b[i] for i in range(3))


def _cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def _normalise(value):
    length = math.sqrt(_dot(value, value))
    if length <= 1e-9:
        return [0.0, 0.0, 1.0]
    return [component / length for component in value]


class OrbitCamera:
    """Orbit/pan/zoom camera with a perspective projection."""

    def __init__(self):
        self.target = [0.0, 0.0, 0.0]
        self.distance = 5.0
        self.yaw = 225.0
        self.pitch = 25.0
        self.fov = 45.0
        self.radius = 1.0

    def fit(self, bounds):
        if not bounds:
            self.target = [0.0, 0.0, 0.0]
            self.radius = 1.0
            self.distance = 3.0
            return
        low, high = bounds["min"], bounds["max"]
        self.target = [(float(low[i]) + float(high[i])) * 0.5
                       for i in range(3)]
        half = [(float(high[i]) - float(low[i])) * 0.5
                for i in range(3)]
        self.radius = max(math.sqrt(_dot(half, half)), 0.05)
        self.distance = self.radius / max(
            math.sin(math.radians(self.fov * 0.5)), 0.1) * 1.25

    def basis(self):
        yaw = math.radians(self.yaw)
        pitch = math.radians(max(-89.0, min(89.0, self.pitch)))
        offset = [
            self.distance * math.cos(pitch) * math.sin(yaw),
            self.distance * math.sin(pitch),
            self.distance * math.cos(pitch) * math.cos(yaw),
        ]
        eye = [self.target[i] + offset[i] for i in range(3)]
        forward = _normalise(_sub(self.target, eye))
        right = _normalise(_cross(forward, [0.0, 1.0, 0.0]))
        up = _normalise(_cross(right, forward))
        return eye, right, up, forward

    def project(self, point, width, height):
        eye, right, up, forward = self.basis()
        relative = _sub(point, eye)
        depth = _dot(relative, forward)
        if depth <= max(self.radius * 0.002, 0.001):
            return None
        focal = (max(height, 1) * 0.5 /
                 math.tan(math.radians(self.fov * 0.5)))
        x = width * 0.5 + _dot(relative, right) * focal / depth
        y = height * 0.5 - _dot(relative, up) * focal / depth
        return x, y, depth

    def orbit(self, dx, dy):
        self.yaw += dx * 0.45
        self.pitch = max(-89.0, min(89.0, self.pitch + dy * 0.45))

    def pan(self, dx, dy):
        _, right, up, _ = self.basis()
        scale = self.distance * 0.0018
        for index in range(3):
            self.target[index] -= right[index] * dx * scale
            self.target[index] += up[index] * dy * scale

    def zoom(self, steps):
        self.distance *= math.exp(-steps * 0.12)
        self.distance = max(self.radius * 0.08,
                            min(self.radius * 500.0, self.distance))


class ModelViewerWindow:
    """Open a local model set in an interactive 3D preview/editor."""

    MAX_PREVIEW_TRIANGLES = 3500

    def __init__(self, parent, model_path, res_root):
        self.parent = parent
        self.model_path = Path(model_path).resolve()
        self.res_root = Path(res_root).resolve()
        self.model = ModelResourceSet(self.model_path, self.res_root)
        self.camera = OrbitCamera()
        self.camera.fit(self.model.bounds)
        self.selected_mesh_index = 0
        self.drag_mode = None
        self.last_pointer = None
        self.wireframe = tk.BooleanVar(value=False)

        self.window = tk.Toplevel(parent)
        self.window.title("Model Viewer / Editor — %s" % self.model_path.name)
        self.window.geometry("1280x820")
        self.window.minsize(900, 620)
        self.window.transient(parent)
        self.window.protocol("WM_DELETE_WINDOW", self._close)
        self._build()
        self._populate_meshes()
        self._select_mesh(0)
        self._render()

    def _build(self):
        outer = ttk.Frame(self.window, padding=8)
        outer.pack(fill="both", expand=True)

        toolbar = ttk.Frame(outer)
        toolbar.pack(fill="x", pady=(0, 6))
        ttk.Button(toolbar, text="Fit model", command=self._fit).pack(
            side="left", padx=(0, 4))
        ttk.Checkbutton(
            toolbar, text="Wireframe", variable=self.wireframe,
            command=self._render).pack(side="left", padx=4)
        ttk.Button(toolbar, text="Save 3 editable files",
                   command=self._save).pack(side="left", padx=4)
        ttk.Button(toolbar, text="Export OBJ",
                   command=self._export_obj).pack(side="left", padx=4)
        ttk.Button(toolbar, text="Export decoded JSON",
                   command=self._export_json).pack(side="left", padx=4)
        ttk.Button(toolbar, text="Import OBJ into selected mesh",
                   command=self._import_obj).pack(side="left", padx=4)
        ttk.Button(toolbar, text="Reload",
                   command=self._reload).pack(side="left", padx=4)

        panes = ttk.Panedwindow(outer, orient="horizontal")
        panes.pack(fill="both", expand=True)
        left = ttk.Frame(panes, width=220)
        center = ttk.Frame(panes)
        right = ttk.Frame(panes, width=245)
        panes.add(left, weight=1)
        panes.add(center, weight=4)
        panes.add(right, weight=1)

        ttk.Label(left, text="Model meshes").pack(anchor="w", pady=(0, 4))
        self.mesh_tree = ttk.Treeview(
            left, columns=("vertices", "triangles"), show="tree headings",
            selectmode="browse")
        self.mesh_tree.heading("#0", text="Render set")
        self.mesh_tree.heading("vertices", text="Verts")
        self.mesh_tree.heading("triangles", text="Tris")
        self.mesh_tree.column("#0", width=150)
        self.mesh_tree.column("vertices", width=55, anchor="e")
        self.mesh_tree.column("triangles", width=55, anchor="e")
        self.mesh_tree.pack(fill="both", expand=True)
        self.mesh_tree.bind("<<TreeviewSelect>>", self._on_mesh_selected)

        self.canvas = tk.Canvas(
            center, background="#20242a", highlightthickness=0,
            takefocus=True)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda _event: self._render())
        self.canvas.bind("<ButtonPress-1>", self._mouse_down_orbit)
        self.canvas.bind("<B1-Motion>", self._mouse_move)
        self.canvas.bind("<ButtonRelease-1>", self._mouse_up)
        self.canvas.bind("<ButtonPress-3>", self._mouse_down_pan)
        self.canvas.bind("<B3-Motion>", self._mouse_move)
        self.canvas.bind("<ButtonRelease-3>", self._mouse_up)
        self.canvas.bind("<ButtonPress-2>", lambda _event: self._fit())
        self.canvas.bind("<MouseWheel>", self._mouse_wheel)
        self.canvas.bind("<Button-4>", lambda _event: self._zoom(1))
        self.canvas.bind("<Button-5>", lambda _event: self._zoom(-1))
        self.canvas.bind("<KeyPress-r>", lambda _event: self._fit())
        self.canvas.bind("<KeyPress-w>", self._toggle_wireframe)

        ttk.Label(
            right, text="Selected mesh",
            font=("Courier New", 9, "bold")).pack(anchor="w", pady=(0, 5))
        self.mesh_info = tk.Text(
            right, height=8, width=28, wrap="word", state="disabled")
        self.mesh_info.pack(fill="x", pady=(0, 10))

        edit = ttk.LabelFrame(right, text="Edit vertex position", padding=8)
        edit.pack(fill="x")
        self.vertex_index = tk.StringVar(value="0")
        self.vertex_x = tk.StringVar()
        self.vertex_y = tk.StringVar()
        self.vertex_z = tk.StringVar()
        for label, variable in (
                ("Index", self.vertex_index), ("X", self.vertex_x),
                ("Y", self.vertex_y), ("Z", self.vertex_z)):
            row = ttk.Frame(edit)
            row.pack(fill="x", pady=2)
            ttk.Label(row, text=label, width=7).pack(side="left")
            ttk.Entry(row, textvariable=variable, width=15).pack(
                side="left", fill="x", expand=True)
        ttk.Button(edit, text="Apply vertex",
                   command=self._apply_vertex).pack(fill="x", pady=(6, 0))
        ttk.Button(edit, text="Load vertex values",
                   command=self._load_vertex).pack(fill="x", pady=(4, 0))

        ttk.Label(
            right,
            text=("Mouse: left-drag orbit, right-drag pan, wheel zoom, "
                  "middle-click fit. R = fit, W = wireframe."),
            wraplength=220, justify="left").pack(anchor="w", pady=(12, 0))

        self.status_var = tk.StringVar(value="")
        ttk.Label(outer, textvariable=self.status_var, anchor="w").pack(
            fill="x", pady=(6, 0))

    def _populate_meshes(self):
        for item in self.mesh_tree.get_children(""):
            self.mesh_tree.delete(item)
        for index, mesh in enumerate(self.model.meshes):
            self.mesh_tree.insert(
                "", "end", iid=str(index),
                text=mesh["name"],
                values=(mesh["vertex_count"], len(mesh["indices"]) // 3))
        summary = "%d mesh(es), %d vertices, %d triangles" % (
            len(self.model.meshes),
            sum(mesh["vertex_count"] for mesh in self.model.meshes),
            sum(len(mesh["indices"]) // 3 for mesh in self.model.meshes))
        havok_items = self.model.havok_resources
        if havok_items:
            havok_versions = [
                item["document"]["sdk_version"]
                for item in havok_items if item.get("document")
                and item["document"].get("sdk_version")
            ]
            version_text = ", ".join(sorted(set(havok_versions))) or "unknown SDK"
            summary += " | Havok TAG0: %s (preserved, not edited)" % version_text
        if self.model.diagnostics:
            self.status_var.set("Loaded with warnings: %s | %s" % (
                " | ".join(self.model.diagnostics[:2]), summary))
        else:
            self.status_var.set(summary)

    def _select_mesh(self, index):
        if not self.model.meshes:
            self.selected_mesh_index = -1
            return
        index = max(0, min(len(self.model.meshes) - 1, int(index)))
        self.selected_mesh_index = index
        item = str(index)
        if self.mesh_tree.exists(item):
            self.mesh_tree.selection_set(item)
            self.mesh_tree.see(item)
        mesh = self.model.meshes[index]
        lines = [
            "Name: %s" % mesh["name"],
            "Node: %s" % (mesh["node"] or "(none)"),
            "Vertex format: %s" % mesh["vertex_format"],
            "Vertices: %d" % mesh["vertex_count"],
            "Triangles: %d" % (len(mesh["indices"]) // 3),
            "Primitive groups: %d" % len(mesh["primitive_groups"]),
            "Materials: %d" % len(mesh["materials"]),
            "UV2: %s" % ("yes" if mesh["uv1"] is not None else "no"),
            "Vertex colours: %s" % ("yes" if mesh["colours"] is not None else "no"),
            "Visual: %s" % Path(mesh["visual_path"]).name,
            "Primitives: %s" % Path(mesh["primitives_path"]).name,
        ]
        self.mesh_info.configure(state="normal")
        self.mesh_info.delete("1.0", "end")
        self.mesh_info.insert("1.0", "\n".join(lines))
        self.mesh_info.configure(state="disabled")
        self._load_vertex()
        self._render()

    def _on_mesh_selected(self, _event=None):
        selection = self.mesh_tree.selection()
        if selection:
            self._select_mesh(int(selection[0]))

    def _current_mesh(self):
        if self.selected_mesh_index < 0 or not self.model.meshes:
            return None
        return self.model.meshes[self.selected_mesh_index]

    def _load_vertex(self):
        mesh = self._current_mesh()
        if mesh is None:
            return
        try:
            index = int(self.vertex_index.get())
        except ValueError:
            index = 0
        if index < 0 or index >= len(mesh["records"]):
            self.status_var.set("Vertex index is outside the selected mesh.")
            return
        position = mesh["records"][index]["position"]
        self.vertex_x.set("%.9g" % position[0])
        self.vertex_y.set("%.9g" % position[1])
        self.vertex_z.set("%.9g" % position[2])

    def _apply_vertex(self):
        mesh = self._current_mesh()
        if mesh is None:
            return
        try:
            index = int(self.vertex_index.get())
            position = [
                float(self.vertex_x.get()), float(self.vertex_y.get()),
                float(self.vertex_z.get()),
            ]
            if index < 0 or index >= len(mesh["records"]):
                raise ValueError("Vertex index is outside the selected mesh")
        except (TypeError, ValueError) as exc:
            messagebox.showerror("Edit vertex", str(exc), parent=self.window)
            return
        record = mesh["records"][index]
        record["position"][:] = position
        self.status_var.set(
            "Edited vertex %d in %s. Save to write the three game resources." %
            (index, mesh["name"]))
        self._render()

    def _fit(self):
        self.camera.fit(self.model.bounds)
        self._render()

    def _toggle_wireframe(self, _event=None):
        self.wireframe.set(not self.wireframe.get())
        self._render()

    def _mouse_down_orbit(self, event):
        self.drag_mode = "orbit"
        self.last_pointer = (event.x, event.y)
        self.canvas.focus_set()

    def _mouse_down_pan(self, event):
        self.drag_mode = "pan"
        self.last_pointer = (event.x, event.y)
        self.canvas.focus_set()

    def _mouse_move(self, event):
        if self.last_pointer is None:
            return
        old_x, old_y = self.last_pointer
        dx, dy = event.x - old_x, event.y - old_y
        self.last_pointer = (event.x, event.y)
        if self.drag_mode == "orbit":
            self.camera.orbit(dx, dy)
        elif self.drag_mode == "pan":
            self.camera.pan(dx, dy)
        self._render()

    def _mouse_up(self, _event):
        self.drag_mode = None
        self.last_pointer = None

    def _mouse_wheel(self, event):
        delta = getattr(event, "delta", 0)
        self._zoom(1 if delta > 0 else -1)

    def _zoom(self, steps):
        self.camera.zoom(steps)
        self._render()

    def _transform_point(self, mesh, position):
        matrix = mesh.get("matrix34")
        if not matrix:
            return [float(x) for x in position]
        x, y, z = (float(v) for v in position)
        return [
            x * matrix[0][0] + y * matrix[1][0] + z * matrix[2][0] + matrix[3][0],
            x * matrix[0][1] + y * matrix[1][1] + z * matrix[2][1] + matrix[3][1],
            x * matrix[0][2] + y * matrix[1][2] + z * matrix[2][2] + matrix[3][2],
        ]

    def _render(self):
        if not hasattr(self, "canvas") or not self.canvas.winfo_exists():
            return
        self.canvas.delete("all")
        width = max(self.canvas.winfo_width(), 1)
        height = max(self.canvas.winfo_height(), 1)
        self._draw_grid(width, height)
        draw_items = []
        preview_total = 0

        mesh_budget = max(
            1, self.MAX_PREVIEW_TRIANGLES // max(1, len(self.model.meshes)))
        for mesh_index, mesh in enumerate(self.model.meshes):
            records = mesh["records"]
            world = [self._transform_point(mesh, record["position"])
                     for record in records]
            indices = mesh["indices"]
            triangle_count = len(indices) // 3
            step = max(1, math.ceil(triangle_count / float(mesh_budget)))
            preview_total += math.ceil(triangle_count / float(step))
            for triangle_index in range(0, triangle_count, step):
                offset = triangle_index * 3
                tri_indices = indices[offset:offset + 3]
                if len(tri_indices) != 3:
                    continue
                if any(int(i) < 0 or int(i) >= len(world) for i in tri_indices):
                    continue
                points = [world[int(i)] for i in tri_indices]
                projected = [
                    self.camera.project(point, width, height)
                    for point in points
                ]
                if any(item is None for item in projected):
                    continue
                depth = sum(item[2] for item in projected) / 3.0
                edge_a = _sub(points[1], points[0])
                edge_b = _sub(points[2], points[0])
                face_normal = _normalise(_cross(edge_a, edge_b))
                light = _normalise([-0.35, 0.85, -0.4])
                shade = max(0.12, min(1.0, 0.35 + 0.65 * abs(_dot(face_normal, light))))
                level = int(55 + shade * 155)
                fill = "#%02x%02x%02x" % (level, level, level)
                coords = [component for item in projected
                          for component in item[:2]]
                draw_items.append((
                    depth, coords, fill, mesh_index == self.selected_mesh_index))

        # Painter's algorithm: far triangles first.
        draw_items.sort(key=lambda item: item[0], reverse=True)
        for _, coords, fill, selected in draw_items:
            outline = "#f0c45a" if selected else fill
            if self.wireframe.get():
                self.canvas.create_polygon(
                    coords, fill="", outline=outline, width=1)
            else:
                self.canvas.create_polygon(
                    coords, fill=fill, outline=outline if selected else fill,
                    width=1 if selected else 0)

        if preview_total and sum(
                len(mesh["indices"]) // 3 for mesh in self.model.meshes
        ) > self.MAX_PREVIEW_TRIANGLES:
            self.canvas.create_text(
                10, 10, anchor="nw", fill="#f0d58a",
                text="Preview is decimated; source geometry is unchanged.")

    def _draw_grid(self, width, height):
        extent = max(self.camera.radius * 2.0, 2.0)
        step = max(1.0, extent / 10.0)
        limit = int(math.ceil(extent / step))
        for index in range(-limit, limit + 1):
            value = index * step
            for start, end in (
                    ([-extent, 0.0, value], [extent, 0.0, value]),
                    ([value, 0.0, -extent], [value, 0.0, extent])):
                a = self.camera.project(start, width, height)
                b = self.camera.project(end, width, height)
                if a and b:
                    self.canvas.create_line(
                        a[0], a[1], b[0], b[1], fill="#343a42", width=1)
        axes = (
            ([0.0, 0.0, 0.0], [extent, 0.0, 0.0], "#c96c6c"),
            ([0.0, 0.0, 0.0], [0.0, extent, 0.0], "#76bd83"),
            ([0.0, 0.0, 0.0], [0.0, 0.0, extent], "#6e9fda"),
        )
        for start, end, color in axes:
            a = self.camera.project(start, width, height)
            b = self.camera.project(end, width, height)
            if a and b:
                self.canvas.create_line(
                    a[0], a[1], b[0], b[1], fill=color, width=2)

    def _save(self):
        try:
            result = self.model.save()
            self._populate_meshes()
            self._select_mesh(max(0, self.selected_mesh_index))
            saved = len(result.get("saved_files", []))
            havok_note = (
                " Havok collision data was preserved unchanged."
                if self.model.havok_resources else "")
            self.status_var.set(
                "Saved and reloaded %d editable resource files.%s" %
                (saved, havok_note))
        except Exception as exc:
            messagebox.showerror("Save model", str(exc), parent=self.window)

    def _export_json(self):
        destination = filedialog.asksaveasfilename(
            parent=self.window, title="Export decoded model resource set",
            initialdir=str(self.model_path.parent),
            initialfile=self.model_path.stem + "_decoded.json",
            defaultextension=".json",
            filetypes=(("JSON document", "*.json"), ("All files", "*.*")))
        if not destination:
            return
        try:
            result = self.model.export_readable_json(destination)
            self.status_var.set(
                "Exported readable JSON: %d model(s), %d visual(s), "
                "%d primitive file(s), %d mesh(es)." %
                (result["model_count"], result["visual_count"],
                 result["primitive_file_count"], result["mesh_count"]))
        except Exception as exc:
            messagebox.showerror(
                "Export decoded JSON", str(exc), parent=self.window)

    def _import_obj(self):
        if self.selected_mesh_index < 0:
            return
        source = filedialog.askopenfilename(
            parent=self.window, title="Import OBJ into selected mesh",
            initialdir=str(self.model_path.parent),
            filetypes=(("Wavefront OBJ", "*.obj"), ("All files", "*.*")))
        if not source:
            return
        try:
            result = self.model.import_obj(source, self.selected_mesh_index)
            self.camera.fit(self.model.bounds)
            self._populate_meshes()
            self._select_mesh(self.selected_mesh_index)
            self.status_var.set(
                "Imported %d vertices / %d triangles into %s. Save to write WoT files." %
                (result["vertices"], result["triangles"], result["mesh"]))
            self._render()
        except Exception as exc:
            messagebox.showerror("Import OBJ", str(exc), parent=self.window)

    def _export_obj(self):
        destination = filedialog.asksaveasfilename(
            parent=self.window, title="Export model geometry to OBJ",
            initialdir=str(self.model_path.parent),
            initialfile=self.model_path.stem + ".obj",
            defaultextension=".obj",
            filetypes=(("Wavefront OBJ", "*.obj"), ("All files", "*.*")))
        if not destination:
            return
        try:
            result = self.model.export_obj(destination)
            self.status_var.set(
                "Exported %d mesh(es), %d vertices to %s" %
                (result["mesh_count"], result["vertex_count"], destination))
        except Exception as exc:
            messagebox.showerror("Export OBJ", str(exc), parent=self.window)

    def _reload(self):
        if not messagebox.askyesno(
                "Reload model", "Discard unsaved edits and reload the linked source resources?",
                parent=self.window):
            return
        try:
            self.model = ModelResourceSet(self.model_path, self.res_root)
            self.camera.fit(self.model.bounds)
            self._populate_meshes()
            self._select_mesh(0)
            self._render()
        except Exception as exc:
            messagebox.showerror("Reload model", str(exc), parent=self.window)

    def _close(self):
        self.window.destroy()


__all__ = ["ModelViewerWindow", "OrbitCamera"]
