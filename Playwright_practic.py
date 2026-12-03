from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://amazon.com")
    page.get_by_role("button", name="Dismiss").click()
    page.locator('//*[@id="twotabsearchtextbox"]').fill("mobiles")
    page.locator('//*[@id="twotabsearchtextbox"]').press("Enter")
    #page.wait_for_load_state("networkidle")
    page.locator("//*[contains(text(),'Apple iPhone 16 128 GB: 5G Mobile Phone with Camera Control, A18 Chip')]").click()



