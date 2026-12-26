"""Central entry point for the standalone WoT model editor GUI.

The editor joins the existing format workers through ModelResourceSet and
uses the interactive 3D viewer for scene inspection and editing.
"""
from pathlib import Path
from tkinter import filedialog

from .model_viewer_window import ModelViewerWindow


class ModelEditor:
    """Own the model-editor launch workflow and its standalone window."""

    def __init__(self, parent, res_root):
        self.parent = parent
        self.res_root = Path(res_root).resolve()
        self.res_root.mkdir(parents=True, exist_ok=True)
        self.viewer = None

    def open(self, model_path=None):
        """Open a .model resource from the project res workspace."""
        if model_path is None:
            model_path = filedialog.askopenfilename(
                parent=self.parent,
                title="Open WoT model resource",
                initialdir=str(self.res_root),
                filetypes=(
                    ("WoT model files", "*.model"),
                    ("All files", "*.*"),
                ),
            )
        if not model_path:
            return None

        selected = Path(model_path).resolve()
        if selected.suffix.lower() != ".model":
            raise ValueError("Select a .model file to open a linked WoT model.")
        try:
            selected.relative_to(self.res_root)
        except ValueError:
            raise ValueError(
                "Model editing is restricted to the project res workspace."
            )

        self.viewer = ModelViewerWindow(
            self.parent, selected, self.res_root)
        return self.viewer


def open_model_editor(parent, res_root, model_path=None):
    """Convenience entry point used by the main application."""
    editor = ModelEditor(parent, res_root)
    return editor.open(model_path)


__all__ = ["ModelEditor", "open_model_editor"]
