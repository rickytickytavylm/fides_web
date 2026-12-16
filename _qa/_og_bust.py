from pathlib import Path

old = "https://ruscatholic.org/share.png"
new = "https://ruscatholic.org/share.png?v=202610312345"
n = 0
for p in Path(".").glob("*.html"):
    t = p.read_text(encoding="utf-8")
    if old not in t:
        continue
    t = t.replace(old, new)
    needle = 'content="' + new + '" />'
    extra = needle + '\n    <meta property="og:image:type" content="image/png" />'
    if "og:image:type" not in t and needle in t:
        t = t.replace(needle, extra, 1)
    p.write_text(t, encoding="utf-8")
    n += 1
print("pages", n)
