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
if hashlib.sha256(data).hexdigest() != "715458d964584d0d03a2e4560530bf7309054b29394abf1e241bee40d09b8d1e":
    raise ValueError("Card does not match the original")
out = root / "dist" / source.name
out.parent.mkdir(exist_ok=True)
out.write_bytes(data)
print(out)
