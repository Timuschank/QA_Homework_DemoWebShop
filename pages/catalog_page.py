from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class CatalogPage(BasePage):
    BOOKS_NAV_LINK = (By.CSS_SELECTOR, "ul.top-menu a[href='/books']")
    PRODUCT_GRID = (By.CSS_SELECTOR, ".product-grid")
    CART_QTY = (By.CSS_SELECTOR, ".header-links .cart-qty")
    BAR_NOTIFICATION = (By.CSS_SELECTOR, "#bar-notification")
    BAR_NOTIFICATION_CONTENT = (By.CSS_SELECTOR, "#bar-notification .content")
    BAR_NOTIFICATION_CLOSE = (By.CSS_SELECTOR, "#bar-notification span.close")

    def open_books_category(self):
        self.click(self.BOOKS_NAV_LINK)
        WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(self.PRODUCT_GRID)
        )

    def get_cart_quantity(self):
        text = self.find(self.CART_QTY).text.strip()
        return int(text.strip("()"))

    def add_product_to_cart(self, product_name):
        before_qty = self.get_cart_quantity()
        add_btn_locator = (
            By.XPATH,
            f"//div[contains(@class, 'item-box')]"
            f"[.//h2[@class='product-title']/a[normalize-space()='{product_name}']]"
            f"//input[contains(@class, 'product-box-add-to-cart-button')]",
        )
        self.click(add_btn_locator)
        WebDriverWait(self.driver, 5).until(
            lambda d: self.get_cart_quantity() == before_qty + 1
        )

    def get_notification_text(self):
        try:
            element = WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(
                    self.BAR_NOTIFICATION_CONTENT
                )
            )
            return element.text.strip()
        except TimeoutException:
            return ""

    def close_notification(self):
        close_buttons = self.driver.find_elements(*self.BAR_NOTIFICATION_CLOSE)
        if close_buttons and close_buttons[0].is_displayed():
            close_buttons[0].click()
            WebDriverWait(self.driver, 5).until(
                expected_conditions.invisibility_of_element_located(
                    self.BAR_NOTIFICATION
                )
            )
