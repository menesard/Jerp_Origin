from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("http://localhost:5000/customers", wait_until="networkidle")

    # Wait for the page to load
    page.wait_for_selector("#customerSearch")

    # Type into the search box
    page.fill("#customerSearch", "test")

    # Take a screenshot
    page.screenshot(path="jules-scratch/verification/verification.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
