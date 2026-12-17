import os
from pathlib import Path
import sys
import webview


def get_resource_path(relative_path: str) -> str:
  """Get the absolute path to a bundled or local resource."""
  base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
  return os.path.join(base_path, relative_path)


if __name__ == "__main__":
  html_path = Path(get_resource_path("blender_studio.html"))
  icon_path = get_resource_path("BlendWeb.ico")

  window = webview.create_window(
      title="BlendWeb",
      url=html_path.as_uri(),
      width=1440,
      height=900,
      min_size=(1024, 600),
      resizable=True,
      background_color="#1d1d1d",
  )

  start_kwargs = {"debug": False}
  if os.path.exists(icon_path):
    start_kwargs["icon"] = icon_path

  webview.start(**start_kwargs)