from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_NAV_LINK = (By.CSS_SELECTOR, "#topcartlink a.ico-cart")
    CART_QTY = (By.CSS_SELECTOR, ".header-links .cart-qty")
    BAR_NOTIFICATION = (By.CSS_SELECTOR, "#bar-notification")
    BAR_NOTIFICATION_CLOSE = (By.CSS_SELECTOR, "#bar-notification span.close")
    CART_ITEM_ROWS = (By.CSS_SELECTOR, "tr.cart-item-row")
    PRODUCT_NAMES = (By.CSS_SELECTOR, "tr.cart-item-row a.product-name")
    REMOVE_CHECKBOXES = (By.CSS_SELECTOR, "tr.cart-item-row input[name='removefromcart']")
    UPDATE_CART_BTN = (By.CSS_SELECTOR, "input[name='updatecart']")
    ORDER_SUMMARY_CONTENT = (By.CSS_SELECTOR, "div.order-summary-content")

    def open_cart(self):
        close_buttons = self.driver.find_elements(*self.BAR_NOTIFICATION_CLOSE)
        if close_buttons and close_buttons[0].is_displayed():
            close_buttons[0].click()
            WebDriverWait(self.driver, 5).until(
                expected_conditions.invisibility_of_element_located(
                    self.BAR_NOTIFICATION
                )
            )
        self.click(self.CART_NAV_LINK)
        WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(
                self.ORDER_SUMMARY_CONTENT
            )
        )

    def get_cart_quantity(self):
        text = self.find(self.CART_QTY).text.strip()
        return int(text.strip("()"))

    def get_cart_item_names(self):
        return [
            el.text.strip() for el in self.driver.find_elements(*self.PRODUCT_NAMES)
        ]

    def remove_product(self, product_name):
        checkbox_locator = (
            By.XPATH,
            f"//tr[contains(@class, 'cart-item-row')]"
            f"[.//a[@class='product-name' and normalize-space()='{product_name}']]"
            f"//input[@name='removefromcart']",
        )
        self.click(checkbox_locator)
        self.click(self.UPDATE_CART_BTN)
        WebDriverWait(self.driver, 5).until(
            lambda d: product_name not in self.get_cart_item_names()
        )

    def clear_cart(self):
        self.open_cart()
        checkboxes = self.driver.find_elements(*self.REMOVE_CHECKBOXES)
        if checkboxes:
            for checkbox in checkboxes:
                checkbox.click()
            self.click(self.UPDATE_CART_BTN)
            WebDriverWait(self.driver, 5).until(lambda d: self.is_cart_empty())

    def get_empty_cart_message(self):
        try:
            element = WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(
                    self.ORDER_SUMMARY_CONTENT
                )
            )
            return element.text.strip()
        except TimeoutException:
            return ""

    def is_cart_empty(self):
        return "Your Shopping Cart is empty!" in self.get_empty_cart_message()
