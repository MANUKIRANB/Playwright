from pathlib import Path

import playwright
import pytest

def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="Chrome", help="browser to use: Chrome or Firefox"
    )

@pytest.fixture(scope="session")
def  usercreds(request):
    return request.param

@pytest.fixture
def browserInsatnce(playwright, request):

    browsername = request.config.getoption("browser_name")
    if browsername == "Chrome":
        browser = playwright.chromium.launch(headless=False)
    elif browsername == "Firefox":
        browser = playwright.firefox.launch(headless=False)
    else:
        raise ValueError(f"Unsupported browser: {browsername}. Choose Chrome or Firefox.")


    context = browser.new_context()
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()
    #
    yield page
    # finally:
    #     results_dir = Path(__file__).resolve().parents[2] / "test-results"
    #     results_dir.mkdir(parents=True, exist_ok=True)
    #     trace_name = request.node.nodeid.replace("/", "_").replace("\\", "_").replace(":", "_")
    #     context.tracing.stop(path=results_dir / f"{trace_name}.zip")
    #     context.close()
    #     browser.close()
