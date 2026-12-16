import re
from pathlib import Path

for name in ('article.html', 'archive.html'):
    p = Path(name)
    t = p.read_text(encoding='utf-8')
    m = re.search(r'<div class="footer-theme">.*?</button></div>', t)
    block = m.group(0)
    t = t.replace(block + '</div>', '</div></div>\n      ' + block, 1)
    p.write_text(t, encoding='utf-8')
    print(name, t.count('footer-theme'), '</div></div>' in t)
