from playwright.sync_api import Page, expect

def test_validate_login_page(page:Page):
    page.goto("https://sgtestinginstituteapp.onrender.com")
    page.wait_for_timeout(3000)
    # validate
    expect(page).to_have_title("S G Software Testing Institute")
    expect(page).to_have_url("https://sgtestinginstituteapp.onrender.com/login")