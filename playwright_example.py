from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)  # headless=False 可看到浏览器窗口
    page = browser.new_page()
    page.goto("https://www.baidu.com")
    page.fill("#kw", "playwright")
    page.click("#su")
    page.wait_for_load_state("networkidle")
    page.screenshot(path="baidu_search.png")
    print("标题:", page.title())
    browser.close()
