"""Regenera la vista previa autónoma después de editar textos.json."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / "textos.json").read_text(encoding="utf-8"))
encoded = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
html = (ROOT / "frontend" / "index.html").read_text(encoding="utf-8")
html = html.replace("/* PREVIEW_DATA */", f"window.PREVIEW_DATA = {encoded};")
(ROOT / "vista_previa.html").write_text(html, encoding="utf-8")
print("Vista previa actualizada: vista_previa.html")
