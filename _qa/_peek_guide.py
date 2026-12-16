# -*- coding: utf-8 -*-
import json
import urllib.request

u = "https://rickytickytavylm-fides-at-ratio-server-d4c9.twc1.net/api/archive/ruscatholic/articles/yak-guides-data"
raw = urllib.request.urlopen(u, timeout=40).read().decode("utf-8", "replace")
art = json.loads(raw).get("article") or {}
ct = art.get("contentText") or art.get("content") or ""
pack = json.loads(ct)
# find retreat
blob = json.dumps(pack, ensure_ascii=False)
i = blob.find("retreat-online")
print("idx", i)
# walk
found = []

def walk(node, path):
    if isinstance(node, dict):
        if node.get("id") == "retreat-online" or node.get("slug") == "retreat-online":
            found.append(node)
        for k, v in node.items():
            walk(v, path + "/" + k)
    elif isinstance(node, list):
        for j, v in enumerate(node):
            walk(v, path + "/" + str(j))

walk(pack, "")
print("found", len(found))
out = []
for node in found:
    out.append(json.dumps(node, ensure_ascii=False)[:4000])
open(r"C:\Users\ricky\OneDrive\Рабочий стол\Новая папка (3)\Ave_Maria\_qa\_guide.txt", "w", encoding="utf-8").write("\n\n----\n\n".join(out))
print("wrote", sum(len(x) for x in out))
