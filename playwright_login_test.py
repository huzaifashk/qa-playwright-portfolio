from playwright.sync_api import Page, expect
def test_successful_login(page: Page):
    # 1. Open the page
    page.goto("https://www.saucedemo.com/")

    # 2. Find elements and perform actions
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()

    # 3. Verify the result (Assertion)
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.get_by_text("Products")).to_be_visible()