from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class RegistrationPage(BasePage):
    REGISTER_NAV_LINK = (By.CSS_SELECTOR, "a.ico-register")
    GENDER_MALE_RADIO = (By.ID, "gender-male")
    GENDER_FEMALE_RADIO = (By.ID, "gender-female")
    FIRST_NAME_INPUT = (By.ID, "FirstName")
    LAST_NAME_INPUT = (By.ID, "LastName")
    EMAIL_INPUT = (By.ID, "Email")
    PASSWORD_INPUT = (By.ID, "Password")
    CONFIRM_PASSWORD_INPUT = (By.ID, "ConfirmPassword")
    REGISTER_BTN = (By.ID, "register-button")
    CONTINUE_BTN = (By.CSS_SELECTOR, "input.register-continue-button")
    RESULT_MESSAGE = (By.CSS_SELECTOR, "div.result")
    LOGOUT_LINK = (By.CSS_SELECTOR, "a.ico-logout")
    EMAIL_ERROR_MESSAGE = (By.CSS_SELECTOR, "span[data-valmsg-for='Email']")
    PASSWORD_ERROR_MESSAGE = (By.CSS_SELECTOR, "span[data-valmsg-for='Password']")
    CONFIRM_PASSWORD_ERROR_MESSAGE = (
        By.CSS_SELECTOR,
        "span[data-valmsg-for='ConfirmPassword']",
    )
    EXISTS_ERROR_MESSAGE = (By.CSS_SELECTOR, "div.validation-summary-errors")

    def open_register_form(self):
        self.click(self.REGISTER_NAV_LINK)

    def select_gender(self, gender="male"):
        if gender.lower() == "female":
            self.click(self.GENDER_FEMALE_RADIO)
        else:
            self.click(self.GENDER_MALE_RADIO)

    def fill_name(self, name):
        self.fill(self.FIRST_NAME_INPUT, name)

    def fill_lastname(self, lastname):
        self.fill(self.LAST_NAME_INPUT, lastname)

    def fill_email(self, email):
        self.fill(self.EMAIL_INPUT, email)

    def fill_password(self, password):
        self.fill(self.PASSWORD_INPUT, password)

    def fill_confirm_password(self, password):
        self.fill(self.CONFIRM_PASSWORD_INPUT, password)

    def submit_register(self):
        self.click(self.REGISTER_BTN)

    def submit_after_register_continue(self):
        self.click(self.CONTINUE_BTN)

    def is_logged_in(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.LOGOUT_LINK)
            )
            return True
        except TimeoutException:
            return False

    def get_registration_result(self):
        try:
            element = WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.RESULT_MESSAGE)
            )
            return element.text.strip()
        except TimeoutException:
            return ""

    def _wait_for_error_text(self, locator, timeout=5):
        try:
            element = WebDriverWait(self.driver, timeout).until(
                lambda d: (
                    el
                    if (el := d.find_element(*locator)).is_displayed()
                    and el.text.strip()
                    else False
                )
            )
            return element.text.strip()
        except TimeoutException:
            return ""

    def get_email_error_message(self):
        return self._wait_for_error_text(self.EMAIL_ERROR_MESSAGE)

    def get_password_error_message(self):
        return self._wait_for_error_text(self.PASSWORD_ERROR_MESSAGE)

    def get_exists_error_message(self):
        try:
            element = WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(
                    self.EXISTS_ERROR_MESSAGE
                )
            )
            return element.text.strip()
        except TimeoutException:
            return ""
