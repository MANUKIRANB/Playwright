import re
from playwright.sync_api import Playwright, sync_playwright, expect


def test_run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://demoqa.com/upload-download")
    page.get_by_role("button", name="Choose File").set_input_files(
        "C:\\Users\manu\TIRUMALA.24.pdf")
    with page.expect_download() as download1_info:
        page.get_by_role("button", name="Download").click()

    download1 = download1_info.value
    print(download1.suggested_filename)
    download_path = "downloads/" + download1.suggested_filename
    download1.save_as(download_path)
    print(download_path)
    # page.get_by_role("listitem").filter(has_text="Text Box").click()
    # page.get_by_role("link", name="Text Box").click()
    # page.get_by_role("link", name="Dynamic Properties").click()
    # page.get_by_role("button", name="Will enable 5 seconds").click()
    # page.get_by_role("button", name="Color Change").click()
    # page.get_by_role("listitem").filter(has_text="Web Tables").click()
    # page.get_by_role("link", name="Web Tables").click()
    # page.get_by_text("FirstPreviousNextLast").click()
    # page.get_by_role("combobox").select_option("50")

    # ---------------------
    context.close()
    browser.close()
