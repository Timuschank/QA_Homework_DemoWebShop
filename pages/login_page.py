from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class LoginPage(BasePage):
    LOGIN_NAV_LINK = (By.CSS_SELECTOR, "a.ico-login")
    EMAIL_INPUT = (By.ID, "Email")
    PASSWORD_INPUT = (By.ID, "Password")
    LOGIN_BTN = (By.CSS_SELECTOR, "input.login-button")
    LOGOUT_LINK = (By.CSS_SELECTOR, "a.ico-logout")
    EMAIL_ERROR_MESSAGE = (By.CSS_SELECTOR, "span[data-valmsg-for='Email']")
    VALIDATION_SUMMARY_ERROR = (By.CSS_SELECTOR, "div.validation-summary-errors")

    def open_login_form(self):
        self.click(self.LOGIN_NAV_LINK)

    def fill_email(self, email):
        self.fill(self.EMAIL_INPUT, email)

    def fill_password(self, password):
        self.fill(self.PASSWORD_INPUT, password)

    def submit_login(self):
        self.click(self.LOGIN_BTN)

    def is_logged_in(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.LOGOUT_LINK)
            )
            return True
        except TimeoutException:
            return False

    def get_error_message(self):
        try:
            element = WebDriverWait(self.driver, 5).until(
                lambda d: (
                    el
                    if (el := d.find_element(*self.EMAIL_ERROR_MESSAGE)).is_displayed()
                    and el.text.strip()
                    else False
                )
            )
            return element.text.strip()
        except TimeoutException:
            return ""

    def get_validation_error(self):
        try:
            element = WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(
                    self.VALIDATION_SUMMARY_ERROR
                )
            )
            return element.text.strip()
        except TimeoutException:
            return ""
