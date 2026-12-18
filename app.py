import json
import os
from pathlib import Path
import sys
import webview


def get_resource_path(relative_path: str) -> str:
  """Get the absolute path to a bundled or local resource."""
  base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
  return os.path.join(base_path, relative_path)


class BlendWebAPI:
  def __init__(self):
    self._window = None

  def set_window(self, window):
    self._window = window

  def save_file(
      self, content: str, default_filename: str = "scene.blend", file_types=None
  ):
    """Open a native Save As dialog and write text/data content to disk."""
    if not self._window:
      return {"ok": False, "error": "Window not initialized"}

    if not file_types:
      file_types = (
          "Blender Scene (*.blend;*.blendweb)",
          "Wavefront OBJ (*.obj)",
          "STL Mesh (*.stl)",
          "JSON Data (*.json)",
          "All files (*.*)",
      )

    result = self._window.create_file_dialog(
        webview.FileDialog.SAVE,
        save_filename=default_filename,
        file_types=file_types,
    )

    if not result:
      return {"ok": False, "cancelled": True}

    target_path = result[0] if isinstance(result, (list, tuple)) else result
    if not target_path:
      return {"ok": False, "cancelled": True}

    try:
      Path(target_path).write_text(content, encoding="utf-8")
      return {"ok": True, "path": str(target_path)}
    except Exception as exc:
      return {"ok": False, "error": str(exc)}

  def save_prefs_json(self, prefs_obj: dict):
    """Save preferences JSON via native Save As dialog."""
    return self.save_file(
        json.dumps(prefs_obj, indent=2),
        default_filename="blendweb_prefs.json",
        file_types=("JSON Files (*.json)", "All files (*.*)"),
    )


if __name__ == "__main__":
  html_path = Path(get_resource_path("blender_studio.html"))
  icon_path = get_resource_path("BlendWeb.ico")

  api = BlendWebAPI()
  window = webview.create_window(
      title="BlendWeb",
      url=html_path.as_uri(),
      width=1440,
      height=900,
      min_size=(1024, 600),
      resizable=True,
      background_color="#1d1d1d",
      js_api=api,
  )
  api.set_window(window)

  start_kwargs = {"debug": False}
  if os.path.exists(icon_path):
    start_kwargs["icon"] = icon_path

  webview.start(**start_kwargs)
