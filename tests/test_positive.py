from selenium.webdriver.common.by import By


# SauceDemo application details
BASE_URL = "https://www.saucedemo.com/"
VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"


def test_application_title(driver):
    """
    Positive Test Case 1:
    Verify the title of the SauceDemo web application.
    """

    driver.get(BASE_URL)

    actual_title = driver.title
    expected_title = "Swag Labs"

    assert actual_title == expected_title, (
        f"Expected title '{expected_title}', "
        f"but got '{actual_title}'"
    )


def test_homepage_url(driver):
    """
    Positive Test Case 2:
    Verify the URL of the SauceDemo homepage.
    """

    driver.get(BASE_URL)

    actual_url = driver.current_url

    assert actual_url == BASE_URL, (
        f"Expected URL '{BASE_URL}', "
        f"but got '{actual_url}'"
    )


def test_valid_login_and_dashboard_url(driver):
    """
    Positive Test Case 3:
    Verify successful login using valid credentials
    and validate the dashboard URL.
    """

    driver.get(BASE_URL)

    # Enter valid username
    driver.find_element(By.ID, "user-name").send_keys(VALID_USERNAME)

    # Enter valid password
    driver.find_element(By.ID, "password").send_keys(VALID_PASSWORD)

    # Click the Login button
    driver.find_element(By.ID, "login-button").click()

    expected_dashboard_url = "https://www.saucedemo.com/inventory.html"
    actual_dashboard_url = driver.current_url

    assert actual_dashboard_url == expected_dashboard_url, (
        f"Expected dashboard URL '{expected_dashboard_url}', "
        f"but got '{actual_dashboard_url}'"
    )


def test_dashboard_page_after_valid_login(driver):
    """
    Positive Test Case 4:
    Verify that the Inventory/Dashboard page is displayed
    after successful login.
    """

    driver.get(BASE_URL)

    # Perform login using valid credentials
    driver.find_element(By.ID, "user-name").send_keys(VALID_USERNAME)
    driver.find_element(By.ID, "password").send_keys(VALID_PASSWORD)
    driver.find_element(By.ID, "login-button").click()

    # Verify that the inventory dashboard is displayed
    inventory_container = driver.find_element(
        By.ID, "inventory_container"
    )

    assert inventory_container.is_displayed(), (
        "Inventory dashboard was not displayed after successful login."
    )