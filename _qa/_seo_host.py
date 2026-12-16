from pathlib import Path
root = Path('.')
old = 'https://rickytickytavylm.github.io/fides_web'
new = 'https://ruscatholic.org'
n = 0
for p in list(root.glob('*.html')) + [root / 'sitemap.xml', root / 'robots.txt']:
    if not p.exists() or p.name.startswith('ruscatholic'):
        continue
    t = p.read_text(encoding='utf-8')
    if old not in t:
        continue
    p.write_text(t.replace(old, new), encoding='utf-8')
    n += 1
print('files', n)
