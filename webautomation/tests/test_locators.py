
from playwright.sync_api import Page, expect

def test_apply_locators(page:Page):
    page.goto("https://sgtestinginstituteapp.onrender.com/")
    page.wait_for_timeout(3000)
    oUsername=page.locator("//input[@name='username']")
    oUsername.fill("pgudi")
    oPwd=page.locator("//input[@name='password']")
    oPwd.fill("pgudi")
    oSignIn=page.locator("//button[normalize-space()='Sign In']")
    oSignIn.click()
    page.wait_for_timeout(3000)