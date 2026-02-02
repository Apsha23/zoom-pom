import pytest
from selenium import webdriver
from utilities import pullconfigurations


@pytest.fixture(scope="class")
def setup_teardown(request):
    # driver = None
    browserobject = pullconfigurations.read_configurations("basic", "browser")

    if browserobject == "chrome":
        driver = webdriver.Chrome()
    elif browserobject == "edge":
        driver = webdriver.Edge()
    elif browserobject == "firefox":
        driver = webdriver.Firefox()
    else:
        raise ValueError("Provide a valid browser name")

    driver.maximize_window()

    url = pullconfigurations.read_configurations("basic", "website")
    driver.get(url)

    request.cls.driver = driver
    yield

    driver.quit()
