from playwright.sync_api import Page

class HomePage:
    def __init__(self,page:Page):
        self.page=page
        self.lnk_logout_link=page.locator("//button[normalize-space()='Logout']")
        self.msg_home_welcome_message=page.locator("//h2[normalize-space()='S G Software Testing Institute']")

    def click_logout(self):
        self.lnk_logout_link.click()
