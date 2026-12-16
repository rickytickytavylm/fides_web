from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.set_viewport_size({"width": 390, "height": 844})
    page.goto("http://127.0.0.1:8777/page.html", wait_until="domcontentloaded", timeout=45000)
    page.wait_for_selector(".app-download-photo img", timeout=20000)
    page.wait_for_timeout(800)
    src = page.eval_on_selector(".app-download-photo img", "el => el.currentSrc || el.src")
    box = page.locator(".app-download-photo").bounding_box()
    img = page.locator(".app-download-photo img").bounding_box()
    print("src", src)
    print("box", box, "img", img)
    if box and img:
        print("ratio", round(box["width"] / box["height"], 3))
    page.locator("#app").screenshot(path="_qa/about-app-mobile.png")
    hero = page.eval_on_selector(".static-photo img", "el => el.currentSrc || el.src")
    print("hero", hero)
    browser.close()
