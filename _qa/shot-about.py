from playwright.sync_api import sync_playwright


def check(page, w, h, name):
    page.set_viewport_size({"width": w, "height": h})
    page.goto("http://127.0.0.1:8777/page.html", wait_until="domcontentloaded", timeout=45000)
    page.wait_for_selector(".static-photo img", timeout=20000)
    page.wait_for_timeout(1500)
    box = page.locator(".static-photo").bounding_box()
    img = page.locator(".static-photo img").bounding_box()
    src = page.eval_on_selector(".static-photo img", "el => el.currentSrc || el.src")
    picture = page.locator(".static-photo picture").count()
    print(name, "figure", box, "img", img, "picture", picture)
    print(" src", src)
    if box and img:
        print(
            " fill",
            round(img["width"] / box["width"], 3),
            "x",
            round(img["height"] / box["height"], 3),
            "ratio",
            round(box["width"] / box["height"], 3),
        )
    page.screenshot(path="_qa/about-%s.png" % name, full_page=False)
    if page.locator(".app-download-photo img").count():
        print(" app src", page.eval_on_selector(".app-download-photo img", "el => el.currentSrc || el.src"))
        print(" app box", page.locator(".app-download-photo").bounding_box())


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.on("pageerror", lambda err: print("PAGEERROR", err))
    check(page, 390, 844, "mobile")
    check(page, 1280, 800, "desktop")
    browser.close()
