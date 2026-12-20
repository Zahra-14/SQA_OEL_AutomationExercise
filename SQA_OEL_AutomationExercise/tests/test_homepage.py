import pytest
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_homepage_loads_successfully():

    # Get the project directory
    project_dir = Path(__file__).resolve().parents[1]

    # Set the ChromeDriver path
    driver_path = project_dir / "drivers" / "chromedriver.exe"

    # Configure ChromeDriver manually
    service = Service(executable_path=str(driver_path))

    # Open Chrome using the specified driver
    driver = webdriver.Chrome(service=service)

    try:
        # Maximize browser window
        driver.maximize_window()

        # Open Automation Exercise website
        driver.get("https://automationexercise.com/")

        # Wait for homepage to load
        wait = WebDriverWait(driver, 15)

        # Verify website title
        assert "Automation Exercise" in driver.title

        # Verify homepage logo is visible
        logo = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "img[alt='Website for automation practice']")
            )
        )

        assert logo.is_displayed()

    finally:
        # Close browser
        driver.quit()
