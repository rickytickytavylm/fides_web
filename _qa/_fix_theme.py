from pathlib import Path

TOGGLE = (
    '<div class="footer-theme">'
    '<span class="footer-theme-label">Оформление</span>'
    '<button type="button" class="theme-toggle" aria-pressed="false" aria-label="Включить оформление «Сумерки»">'
    '<span class="theme-toggle-track" aria-hidden="true">'
    '<svg class="theme-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3.5" fill="none" stroke="currentColor" stroke-width="1.7"/>'
    '<path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M18.7 5.3l-1.4 1.4M6.7 17.3l-1.4 1.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>'
    '<svg class="theme-moon" viewBox="0 0 24 24"><path d="M19.2 15.3A7.7 7.7 0 0 1 8.7 4.8 7.8 7.8 0 1 0 19.2 15.3Z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>'
    '<i></i></span></button></div>'
)

def insert_before_footer_end(html, marker):
    idx = html.find(marker)
    if idx == -1 or 'footer-theme' in html[idx:idx + 4000]:
        return html
    end = html.find('</footer>', idx)
    if end == -1:
        return html
    close_div = html.rfind('</div>', idx, end)
    at = close_div if close_div != -1 else end
    return html[:at] + TOGGLE + html[at:]

books = picks = feet = 0
for p in Path('.').glob('*.html'):
    if p.name.startswith('ruscatholic'):
        continue
    t = p.read_text(encoding='utf-8')
    n = t.replace('class="lib-btn" href="library.html"', 'class="head-book" href="library.html"')
    n = n.replace("localStorage.getItem('yak_theme')", "localStorage.getItem('yak_theme_pick')")
    if 'class="portal-footer"' in n:
        n2 = insert_before_footer_end(n, 'class="portal-footer"')
        if n2 != n:
            feet += 1
        n = n2
    elif 'class="site-footer' in n:
        n2 = insert_before_footer_end(n, 'class="site-footer')
        if n2 != n:
            feet += 1
        n = n2
    if n != t:
        if 'head-book' in n and 'head-book' not in t:
            books += 1
        if 'yak_theme_pick' in n and 'yak_theme_pick' not in t:
            picks += 1
        p.write_text(n, encoding='utf-8')
print('books', books, 'picks', picks, 'feet', feet)
