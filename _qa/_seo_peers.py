import re
import urllib.request

urls = [
    "https://xn----7sbocmxidei1bb9cwe.xn--p1ai/",
    "https://xn----7sbadh7aod9aapsnr.xn--p1ai/",
]
for u in urls:
    print("====", u)
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    html = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")
    titles = re.findall(r"<title>(.*?)</title>", html, re.I | re.S)
    desc = re.findall(r'name="description" content="(.*?)"', html, re.I)
    lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.I | re.S)
    open("_qa/_seo_peers.txt", "a", encoding="utf-8").write(
        "==== " + u + "\n"
        + "title " + (titles[0][:200].strip() if titles else "") + "\n"
        + "desc " + (desc[0][:300] if desc else "") + "\n"
        + "ldjson " + str(len(lds)) + " FAQ " + str("FAQPage" in html) + "\n"
        + "\n".join(re.sub(r"\s+", " ", b)[:800] for b in lds[:3])
        + "\n\n"
    )
