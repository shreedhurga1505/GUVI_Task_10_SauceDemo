# GUVI Task 10 - Selenium Automation Testing

## Project Overview

This project is developed as part of the GUVI Task 10 Selenium Automation Testing assignment.

The project automates functional validation of the SauceDemo web application using Python, Selenium WebDriver, and Pytest.

## Application Under Test

**Application:** SauceDemo

**URL:** https://www.saucedemo.com/

**Valid Username:** standard_user

**Valid Password:** secret_sauce

## Objectives

The objectives of this task are:

- Verify the title of the web application.
- Verify the homepage URL.
- Verify successful login using valid credentials.
- Verify the dashboard URL after successful login.
- Validate negative login scenarios.
- Extract webpage content using Selenium.
- Generate Pytest HTML reports for positive and negative test cases.

## Technologies Used

- Python
- Selenium WebDriver
- Pytest
- Pytest-HTML
- Google Chrome
- Visual Studio Code

## Project Structure

```text
GUVI_Task_10_SauceDemo/
│
├── tests/
│   ├── test_positive.py
│   └── test_negative.py
│
├── reports/
│   ├── positive_report.html
│   └── negative_report.html
│
├── conftest.py
├── extract_webpage.py
├── Webpage_task_11.txt
├── requirements.txt
└── README.md

Test Coverage
Positive Test Cases
Verify the application title.
Verify the homepage URL.
Verify successful login and dashboard URL.
Verify the dashboard page after successful login.
Negative Test Cases
Verify login with an invalid username.
Verify login with an invalid password.
Verify login with empty username and password.
Test Execution

The positive test cases can be executed using:

python -m pytest tests/test_positive.py -v

The negative test cases can be executed using:

python -m pytest tests/test_negative.py -v
HTML Report Generation

Generate the positive test report:

python -m pytest tests/test_positive.py -v --html=reports/positive_report.html --self-contained-html

Generate the negative test report:

python -m pytest tests/test_negative.py -v --html=reports/negative_report.html --self-contained-html
Webpage Content Extraction

The extract_webpage.py script uses Selenium WebDriver to extract the visible webpage content from SauceDemo.

Run:

python extract_webpage.py

The extracted content is saved in:

Webpage_task_11.txt
Test Execution Summary
Test Suite	Test Cases	Result
Positive Test Cases	4	4 Passed
Negative Test Cases	3	3 Passed
Total	7	7 Passed
Conclusion

The SauceDemo application was successfully validated using Selenium WebDriver and Pytest.

All implemented positive and negative test cases passed successfully, and HTML execution reports were generated for both test suites.