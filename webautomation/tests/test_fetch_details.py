from playwright.sync_api import Page, expect

def test_capture_title_url(page:Page):
    page.goto("https://sgtestinginstituteapp.onrender.com/")
    page.wait_for_timeout(3000)
    # title
    title=page.title()
    print("title of Web Page :",title)
    # url
    url=page.url
    print("URL of Web Page :",url)