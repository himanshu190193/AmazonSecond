import pytest
from pytest_metadata.plugin import metadata_key
from selenium import webdriver

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome",
                     help="specify the browser : chrome or firefox or edge")
@pytest.fixture
def browser(request):
    return request.config.getoption("--browser")

@pytest.fixture
def setup(browser):
    global driver
    if browser == "chrome":
        driver = webdriver.Chrome()
        return driver
    elif browser == "firefox":
        driver = webdriver.Firefox()
        return driver
    elif browser == "edge":
        driver = webdriver.Edge()
        return driver
    else:
        raise Exception("Unknown browser")
    return driver


def pytest_configure(config):
    config.stash[metadata_key]['Project Name'] = "Amazon"
    config.stash[metadata_key]['Project Version'] = "1.0"
    config.stash[metadata_key]['Tester'] = "Himanshu"

@pytest.mark.optionalhook
def pytest_metadat(metadata):
    metadata.pop('JAVA_HOME', None)
    metadata.pop('Plugins', None)

