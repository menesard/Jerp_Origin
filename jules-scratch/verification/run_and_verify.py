import threading
import time
import sys
import os
from playwright.sync_api import sync_playwright

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from JerpWS_v4_0_2.run import app

def run_app():
    app.run(host='0.0.0.0', port=5000)

def run_verification(playwright):
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()

    try:
        page.goto("http://localhost:5000/customers", wait_until="networkidle")
        page.wait_for_selector("#customerSearch")
        page.fill("#customerSearch", "test")
        page.screenshot(path="jules-scratch/verification/verification.png")
    finally:
        browser.close()

if __name__ == '__main__':
    server_thread = threading.Thread(target=run_app)
    server_thread.daemon = True
    server_thread.start()
    time.sleep(2)  # Sunucunun başlaması için bekle

    with sync_playwright() as playwright:
        run_verification(playwright)
