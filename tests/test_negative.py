from selenium.webdriver.common.by import By


# SauceDemo application details
BASE_URL = "https://www.saucedemo.com/"
VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"


def test_invalid_username(driver):
    """
    Negative Test Case 1:
    Verify that login fails when an invalid username
    is provided with a valid password.
    """

    driver.get(BASE_URL)

    # Enter invalid username
    driver.find_element(By.ID, "user-name").send_keys("invalid_user")

    # Enter valid password
    driver.find_element(By.ID, "password").send_keys(VALID_PASSWORD)

    # Click the Login button
    driver.find_element(By.ID, "login-button").click()

    # Verify that an error message is displayed
    error_message = driver.find_element(
        By.CSS_SELECTOR,
        "h3[data-test='error']"
    )

    assert error_message.is_displayed(), (
        "Error message was not displayed for invalid username."
    )


def test_invalid_password(driver):
    """
    Negative Test Case 2:
    Verify that login fails when an invalid password
    is provided with a valid username.
    """

    driver.get(BASE_URL)

    # Enter valid username
    driver.find_element(By.ID, "user-name").send_keys(VALID_USERNAME)

    # Enter invalid password
    driver.find_element(By.ID, "password").send_keys("invalid_password")

    # Click the Login button
    driver.find_element(By.ID, "login-button").click()

    # Verify that an error message is displayed
    error_message = driver.find_element(
        By.CSS_SELECTOR,
        "h3[data-test='error']"
    )

    assert error_message.is_displayed(), (
        "Error message was not displayed for invalid password."
    )


def test_empty_username_and_password(driver):
    """
    Negative Test Case 3:
    Verify that login fails when username and password
    fields are left empty.
    """

    driver.get(BASE_URL)

    # Click Login without entering credentials
    driver.find_element(By.ID, "login-button").click()

    # Verify that a validation message is displayed
    error_message = driver.find_element(
        By.CSS_SELECTOR,
        "h3[data-test='error']"
    )

    assert error_message.is_displayed(), (
        "Validation message was not displayed for empty credentials."
    )