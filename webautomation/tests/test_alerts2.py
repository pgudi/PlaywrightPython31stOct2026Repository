from playwright.sync_api import Page, expect

def test_handle_simple_alert(page:Page):
    page.goto("file:///D:/PythonPlaywrightAutomation4/Currentworkspace/PlaywrightPython31stOct2026Repository/webautomation/HTMLLearning/AlertsDemo.html")
    page.wait_for_timeout(3000)
    # Handle Simple Alert
    # def handle_alert(dialog):
    #     message=dialog.message
    #     print("Message :",message)
    #     dialog.accept()

    page.on("dialog", lambda dialog:(print("Message :",dialog.message),dialog.accept()))
    page.locator("//button[text()='Simple JS Alert']").click()
    page.wait_for_timeout(3000)
    expect(page.locator("//p[@id='result']")).to_have_text("Result: Clicked on OK Button")


def test_handle_confirm_alert(page:Page):
    page.goto("file:///D:/PythonPlaywrightAutomation4/Currentworkspace/PlaywrightPython31stOct2026Repository/webautomation/HTMLLearning/AlertsDemo.html")
    page.wait_for_timeout(3000)
    # Handle Confirm Alert
    # def handle_alert(dialog):
    #     message=dialog.message
    #     print("Message :",message)
    #     dialog.accept()

    page.on("dialog", lambda dialog:(print("Message :",dialog.message),dialog.accept()))
    page.locator("//button[text()='Confirm JS Alert']").click()
    page.wait_for_timeout(3000)
    expect(page.locator("//p[@id='result']")).to_have_text("Result: Clicked on OK Button")

def test_handle_prompt_alert(page:Page):
    page.goto("file:///D:/PythonPlaywrightAutomation4/Currentworkspace/PlaywrightPython31stOct2026Repository/webautomation/HTMLLearning/AlertsDemo.html")
    page.wait_for_timeout(3000)
    # Handle Simple Alert
    # def handle_alert(dialog):
    #     message=dialog.message
    #     print("Message :",message)
    #     dialog.accept("PLAYWRIGHT AUTOMATION")

    page.on("dialog", lambda dialog:(print("Message :",dialog.message),dialog.accept("PLAYWRIGHT AUTOMATION")))
    page.locator("//button[text()='Prompt JS Alert']").click()
    page.wait_for_timeout(3000)
    expect(page.locator("//p[@id='result']")).to_have_text("Result: PLAYWRIGHT AUTOMATION")