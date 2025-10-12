from playwright.sync_api import sync_playwright, expect
import os

def run(playwright):
    browser = playwright.chromium.launch()
    page = browser.new_page()

    # Get the absolute path to the index.html file
    file_path = os.path.abspath('index.html')

    # Navigate to the local HTML file
    page.goto(f'file://{file_path}')

    # Find the link by its text content
    email_link = page.get_by_role("link", name="24ds2000026@ds.study.iitm.ac.in")

    # Assert that the link is visible and has the correct href
    expect(email_link).to_be_visible()
    expect(email_link).to_have_attribute("href", "mailto:24ds2000026@ds.study.iitm.ac.in")

    # Take a screenshot
    page.screenshot(path="jules-scratch/verification/verification.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)