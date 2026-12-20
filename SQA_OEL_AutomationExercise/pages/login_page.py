from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    # Constructor
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    # Locators
    email_field = (By.CSS_SELECTOR, "input[data-qa='login-email']")
    password_field = (By.CSS_SELECTOR, "input[data-qa='login-password']")
    login_button = (By.CSS_SELECTOR, "button[data-qa='login-button']")

    # Open login page
    def open_login_page(self):
        self.driver.get("https://automationexercise.com/login")

    # Perform login
    def login(self, email, password):

        email_input = self.wait.until(
            EC.visibility_of_element_located(self.email_field)
        )
        email_input.send_keys(email)

        password_input = self.wait.until(
            EC.visibility_of_element_located(self.password_field)
        )
        password_input.send_keys(password)

        self.driver.find_element(*self.login_button).click()

    # Get current page text
    def get_page_text(self):
        return self.driver.find_element(By.TAG_NAME, "body").text
