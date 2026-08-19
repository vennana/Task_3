from selenium.webdriver import ActionChains

from config import BASE_URL
from pages.base_page import BasePage
from pages.locators import ConstructorPageLocators, HeaderLocators


class ConstructorPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = ConstructorPageLocators()

    def open(self):
        self.open_page(BASE_URL)

    def open_account(self):
        self.click(HeaderLocators.ACCOUNT)

    def open_feed(self):
        self.click(HeaderLocators.FEED)

    def open_first_ingredient(self):
        self.click(self.locators.INGREDIENTS)

    def close_modal(self):
        self.click(self.locators.CLOSE_MODAL)

    def ingredient_modal_is_visible(self):
        return self.find_element(self.locators.INGREDIENT_MODAL_TITLE).is_displayed()

    def ingredient_modal_is_closed(self):
        return self.wait_until_invisible(self.locators.INGREDIENT_MODAL_TITLE)

    def get_bun_counter(self):
        element = self.find_element(self.locators.BUN)
        counter = element.find_element(*self.locators.INGREDIENT_COUNTER)
        return int(counter.text)

    def add_bun(self):
        self._drag_ingredient(self.locators.BUN)

    def add_sauce(self):
        self._drag_ingredient(self.locators.SAUCE)

    def _drag_ingredient(self, ingredient_locator):
        source = self.find_element(ingredient_locator)
        target = self.find_element(self.locators.CONSTRUCTOR)
        ActionChains(self.driver).move_to_element(source).click_and_hold().move_to_element(target).release().perform()

    def place_order(self):
        self.click(self.locators.ORDER_BUTTON)

    def order_number_is_visible(self):
        return self.find_element(self.locators.ORDER_NUMBER_MODAL).is_displayed()

    def is_order_modal_present(self):
        """Проверяет, присутствует ли модальное окно с номером заказа (без ожидания)"""
        try:
            return self.find_element(self.locators.ORDER_NUMBER_MODAL).is_displayed()
        except:
            return False

    def bun_counter_increased(self, before):
        return self.wait.until(lambda _: self.get_bun_counter() > before)

    def get_order_number(self):
        return self.find_element(self.locators.ORDER_NUMBER_MODAL).text.replace("#", "").strip()

    def close_order_modal(self):
        self.click(self.locators.CLOSE_MODAL)