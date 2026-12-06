from playwright.sync_api import Page, expect

def test_login_test(page:Page):
    page.goto("https://sgtestinginstituteapp.onrender.com/")
    page.wait_for_timeout(3000)
    # Login Action
    page.locator("//input[@name='username']").fill("pgudi")
    page.locator("input[name='password']").fill("pgudi")
    page.locator("//button[normalize-space()='Sign In']").click()
    page.wait_for_timeout(3000)
    expect(page.locator("//h2[normalize-space()='S G Software Testing Institute']")).to_have_text("S G Software Testing Institute")

