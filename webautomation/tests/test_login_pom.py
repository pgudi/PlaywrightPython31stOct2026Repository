from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.home_page import HomePage


def test_login_logout_pom(page:Page):
    # Navigate URL
    page.goto("https://sgtestinginstituteapp.onrender.com/")
    page.wait_for_timeout(3000)
    oLogin=LoginPage(page)
    oHome=HomePage(page)
    # Login Action
    oLogin.set_user_name("pgudi")
    oLogin.set_password("pgudi")
    oLogin.click_signin()
    page.wait_for_timeout(3000)
    # Validate Home Page
    expect(oHome.msg_home_welcome_message).to_have_text("S G Software Testing Institute")
    # Logout Action
    oHome.click_logout()
    # Validate Login Page
    expect(oLogin.msg_login_message).to_be_visible()

