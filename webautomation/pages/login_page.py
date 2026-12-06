from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page:Page):
        self.page=page
        self.txt_username_field=page.locator("//input[@name='username']")
        self.txt_password_field=page.locator("//input[@name='password']")
        self.btn_signin_button=page.locator("//button[normalize-space()='Sign In']")
        self.msg_login_message=page.locator("//h2[normalize-space()='Login']")

    
    def set_user_name(self,username):
        self.txt_username_field.fill(username)

    def set_password(self,password):
        self.txt_password_field.fill(password)

    def click_signin(self):
        self.btn_signin_button.click()
