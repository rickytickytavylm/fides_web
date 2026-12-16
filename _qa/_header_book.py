import re
from pathlib import Path

old_btn = (
    '<button type="button" class="theme-toggle" aria-pressed="false" aria-label="Включить оформление «Сумерки»">'
    '<span class="theme-toggle-track" aria-hidden="true">'
    '<svg class="theme-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3.5" fill="none" stroke="currentColor" stroke-width="1.7"/>'
    '<path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M18.7 5.3l-1.4 1.4M6.7 17.3l-1.4 1.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>'
    '<svg class="theme-moon" viewBox="0 0 24 24"><path d="M19.2 15.3A7.7 7.7 0 0 1 8.7 4.8 7.8 7.8 0 1 0 19.2 15.3Z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>'
    '<i></i></span></button>'
)
book = (
    '<a class="lib-btn" href="library.html" aria-label="Библиотека">'
    '<svg viewBox="0 0 24 24" aria-hidden="true">'
    '<path d="M4.5 6.2c2.2-.8 4.4-.5 7.5 1.4 3.1-1.9 5.3-2.2 7.5-1.4v12.2c-2.2-.7-4.4-.4-7.5 1.4-3.1-1.8-5.3-2.1-7.5-1.4V6.2Z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>'
    '<path d="M12 7.6v12.2" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>'
    '</svg></a>'
)
boot = (
    '<script id="yak_theme_boot">try{var t=localStorage.getItem(\'yak_theme\');'
    'if(t!==\'light\'&&t!==\'twilight\')t=matchMedia(\'(prefers-color-scheme: dark)\').matches?\'twilight\':\'light\';'
    'document.documentElement.dataset.theme=t;'
    'document.documentElement.style.colorScheme=t===\'twilight\'?\'dark\':\'light\''
    '}catch(e){document.documentElement.dataset.theme=\'light\'}</script>'
)
boot_re = re.compile(r'<script id="yak_theme_boot">[\s\S]*?</script>')
btns = boots = 0
for p in Path('.').glob('*.html'):
    t = p.read_text(encoding='utf-8')
    n = t
    if old_btn in n:
        n = n.replace(old_btn, book)
        btns += 1
    if 'yak_theme_boot' in n:
        n2, k = boot_re.subn(boot, n, count=1)
        if k:
            n = n2
            boots += 1
    if n != t:
        p.write_text(n, encoding='utf-8')
print('buttons', btns, 'boots', boots)
