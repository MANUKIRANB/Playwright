import json
from pathlib import Path
import sys

import pytest

# pageObjects lives beside Utils under the playwright directory.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pageObjects.login import LoginPage
from pageObjects.AddtoCart import Dashboard

with (Path(__file__).resolve().parents[1] / "Data" / "Creds.json").open() as f:
    user_credentials = json.load(f)
    print(user_credentials)
    usercreds_list = user_credentials["usercredentials"]

@pytest.mark.regression
@pytest.mark.parametrize("usercreds",usercreds_list)
def test_framework_web(browserInsatnce, usercreds):

    useremail = usercreds["userEmail"]
    userpass = usercreds["userPassword"]


    login_page = LoginPage(browserInsatnce)
    login_page.navigate()
    login_page.login(useremail, userpass)

    dashboard = Dashboard(browserInsatnce)
    dashboard.addproductstocart()











    #expect(page.locator(".media-body")).to_have_count(2)



