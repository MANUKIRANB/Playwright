from time import time, sleep
import time
from playwright.sync_api import Page, expect, Playwright
from selenium.webdriver.common.devtools.v144 import page


def test_UIchecks(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button",name="Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()
    time.sleep(10)
    #alerts
    page.on("dialog",lambda dialog: dialog.accept())
    page .get_by_role("button",name="Confirm").click()

    #Frames
    pageframe = page.frame_locator("#courses-iframe")
    pageframe.get_by_role("link",name="All Access plan").click()
    expect(pageframe.locator("body")).to_contain_text("Happy Subscibers")



def test_tables(page:Page):
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    for index in range(page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="price").count()>0:
            pricecoulumn = index
            print(f"Price column value is {pricecoulumn}")
            break

    ricerow = page.locator("tr").filter(has_text="Rice")
    expect(ricerow.locator("td").nth(pricecoulumn)).to_have_text("37")

def test_tabe2(page:Page):
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    for index in range(page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Discount").count()>0:
            discountcolumn = index
            print(f"Discount column value is {discountcolumn}")
            break

    tomato = page.locator("tr").filter(has_text="Tomato")
    expect(tomato.locator("td").nth(discountcolumn)).to_have_text("26")


def test_run(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.locator("#dropdown-class-example").select_option("option1")
    page.locator("#checkBoxOption1").check()
    page.get_by_role("button", name="Hide").click()
    page.get_by_role("button", name="Show").click()
    page.locator("#checkBoxOption1").uncheck()

    # ---------------------
    context.close()
    browser.close()




