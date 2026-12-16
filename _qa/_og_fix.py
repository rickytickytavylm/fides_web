# -*- coding: utf-8 -*-
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parents[1]
src = root / "share.png"
im = Image.open(src).convert("RGB")
out = root / "og.jpg"
im.save(out, "JPEG", quality=90, optimize=True, progressive=False)
print("og.jpg", out.stat().st_size, im.size)

old_url = "https://ruscatholic.org/share.png?v=202610312343"
new_url = "https://ruscatholic.org/og.jpg"
old_type = '<meta property="og:image:type" content="image/png" />'
new_type = '<meta property="og:image:type" content="image/jpeg" />'
cache = '    <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate" />\n'

for f in root.glob("*.html"):
    text = f.read_text(encoding="utf-8")
    nxt = text.replace(old_url, new_url).replace(old_type, new_type).replace(cache, "")
    if nxt != text:
        f.write_text(nxt, encoding="utf-8", newline="\n")
        print("patched", f.name)
