from playwright.sync_api import sync_playwright

def test_visit_example():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Step 1: Buka website dummy
        page.goto("https://example.com")

        # Step 2: Validasi title
        assert "Example Domain" in page.title()

        # Step 3: Validasi heading
        heading = page.locator("h1").inner_text()
        assert heading == "Example Domain"

        # Screenshot (optional, bagus buat evidence di Squash)
        page.screenshot(path="example_homepage.png")

        browser.close()
