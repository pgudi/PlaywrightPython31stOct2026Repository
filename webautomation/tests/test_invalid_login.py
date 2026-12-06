from playwright.sync_api import Page, expect

def test_invalid_login_validation(page:Page):
    page.goto("https://sgtestinginstituteapp.onrender.com/")
    page.wait_for_timeout(3000)
    # Invalid Login Action
    page.locator("xpath=//input[@name='username']").fill("pgudi123")
    page.locator("xpath=//input[@name='password']").fill("pgudi123")
    page.locator("xpath=//button[normalize-space()='Sign In']").click()
    page.wait_for_timeout(3000)
    # Validate Error Message
    expect(page.locator("xpath=//p[normalize-space()='Invalid username or password']")).to_be_visible()