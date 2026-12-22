"""Rebuild the original self-contained card with Python 3."""
import base64
import hashlib
import re
from pathlib import Path

root = Path(__file__).resolve().parent
source = root / "Merry-Christmas-Brodie.html"

def embed(match):
    image = (root / match.group(0)).read_bytes()
    return "data:image/png;base64," + base64.b64encode(image).decode("ascii")

html = re.sub(r"assets/[a-z0-9-]+\.png", embed, source.read_text(encoding="utf-8"))
data = html.encode("utf-8")
if hashlib.sha256(data).hexdigest() != "8b01ff01f5f76d07a5ac0c6d5e5609ee45b3bff784d83477aa50ee3d04119eb1":
    raise ValueError("Card does not match the original")
out = root / "dist" / source.name
out.parent.mkdir(exist_ok=True)
out.write_bytes(data)
print(out)
