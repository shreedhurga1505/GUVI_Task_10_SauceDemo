import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    """
    Creates and configures a Chrome WebDriver instance
    for each test case.
    """

    driver = webdriver.Chrome()
    driver.maximize_window()

    yield driver

    driver.quit()