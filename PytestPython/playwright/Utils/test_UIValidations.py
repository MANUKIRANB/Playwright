from typing import DefaultDict

import time
from playwright.sync_api import Page, expect
from pygments.lexer import words


def test_uivalidations(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()
    iphoneproduct =page.locator("app-card").filter(has_text="iphone X")
    iphoneproduct.get_by_role("button").click()
    samsungproduct = page.locator("app-card").filter(has_text="Samsung Note 8")
    samsungproduct.get_by_role("button").click()
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)



def test_windowhandles(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    with page.expect_popup() as newpage:

        page.locator("a.blinkingText").nth(0).click()
        childpage = newpage.value

        time.sleep(10)
        textmanu =childpage.locator(".red").text_content()
        print(textmanu)
        words =textmanu.split("us at")
        email = words[1].strip().split(" ")[0]
        assert email == "mentor@rahulshettyacademy.com"



