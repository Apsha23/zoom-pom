import pytest
from pages.login_page import HomePage


@pytest.mark.usefixtures("setup_teardown")

class TestLogin:
    def test1_login(self):
        homepageobj = HomePage(self.driver)
        homepageobj.login_page("qa005@gs.pad.zone","HPIConf-123")
