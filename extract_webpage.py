from selenium import webdriver


BASE_URL = "https://www.saucedemo.com/"
OUTPUT_FILE = "Webpage_task_11.txt"


def extract_webpage_content():
    """
    Opens the SauceDemo homepage and extracts the complete
    visible webpage content into the required text file.
    """

    driver = webdriver.Chrome()

    try:
        # Open the SauceDemo homepage
        driver.get(BASE_URL)

        # Extract the complete visible text from the webpage
        webpage_content = driver.find_element("tag name", "body").text

        # Save the extracted content into the required text file
        with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
            file.write(webpage_content)

        print(f"Webpage content successfully saved to {OUTPUT_FILE}")

    finally:
        # Close the browser after extraction
        driver.quit()


if __name__ == "__main__":
    extract_webpage_content()