from playwright.sync_api import Page, expect

def test_create_customer_delete(page:Page):
    page.goto("https://sgtestinginstituteapp.onrender.com/")
    page.wait_for_timeout(3000)
    # Login Action
    page.locator("//input[@name='username']").fill("pgudi")
    page.locator("//input[@name='password']").fill("pgudi")
    page.locator("//button[normalize-space()='Sign In']").click()
    page.wait_for_timeout(3000)
    expect(page.locator("//h2[normalize-space()='S G Software Testing Institute']")).to_contain_text("S G Software Testing Institute")
    # Navigate to Customers
    page.locator("//a[normalize-space()='Customers']").click()
    expect(page.locator("//h4[normalize-space()='Display Customers']")).to_be_visible()
    page.locator("//a[normalize-space()='Add Customer']").click()
    page.wait_for_timeout(2000)
    expect(page.locator("//h3[normalize-space()='Add Customer']")).to_be_visible()
    # Create Customer
    page.locator("//input[@placeholder='Enter Customer Name']").fill("auto_cust_demo1")
    page.locator("//input[@placeholder='Enter EmailId']").fill("auto_cust_demo1@sg.com")
    page.locator("//input[@placeholder='Enter Location']").fill("Dallas")
    page.locator("//input[@placeholder='Enter Description']").fill("Testing Purpose")
    page.wait_for_timeout(2000)
    page.locator("//button[normalize-space()='Save']").click()
    page.wait_for_timeout(3000)
    # Handling Alert
    page.on("dialog", lambda dialog:(print("Message :",dialog.message), dialog.accept()))
    page.locator("//td[text()='auto_cust_demo1']/following-sibling::td/following-sibling::td/following-sibling::td/following-sibling::td/button[2]").click()
    page.wait_for_timeout(3000)
    # Logout Action
    page.locator("//button[normalize-space()='Logout']").click()
    page.wait_for_timeout(3000)