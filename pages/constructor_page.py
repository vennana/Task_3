# pages/constructor_page.py

from pages.base_page import BasePage
from pages.locators import ConstructorPageLocators
from config import BASE_URL
import time


class ConstructorPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = BASE_URL
        self.locators = ConstructorPageLocators()

    def open(self):
        self.open_page(self.url)

    def click_constructor(self):
        self.open_page(BASE_URL)

    def click_feed(self):
        self.click_element(self.locators.FEED_LINK)

    def add_bun_to_order(self):
        # Добавляет булку в заказ
        
        # Кликаем по булке
        self.click_element(self.locators.BUN_ITEM)
        # Ждем появления модалки
        self.wait_for_element_visible(self.locators.MODAL_TITLE)
        # Закрываем модалку
        self.click_element(self.locators.CLOSE_MODAL_BUTTON)
        time.sleep(0.5)
        return True

    def add_ingredient_to_order(self, ingredient_locator):
        # Добавляет ингредиент в заказ

        self.click_element(ingredient_locator)
        self.wait_for_element_visible(self.locators.MODAL_TITLE)
        self.click_element(self.locators.CLOSE_MODAL_BUTTON)
        time.sleep(0.5)
        return True

    def place_order(self):
        # Скроллим к кнопке и кликаем
        order_button = self.find_element(self.locators.ORDER_BUTTON)
        if order_button:
            self.driver.execute_script("arguments[0].scrollIntoView(true);", order_button)
            time.sleep(0.5)
            self.click_element(self.locators.ORDER_BUTTON)

    def get_order_number(self):
        element = self.find_element(self.locators.ORDER_NUMBER_MODAL)
        return element.text if element else ""

    def close_order_modal(self):
        close_buttons = self.find_elements(self.locators.CLOSE_MODAL_BUTTON)
        if close_buttons:
            self.driver.execute_script("arguments[0].click();", close_buttons[0])

    def is_order_modal_visible(self):
        return self.is_element_present(self.locators.ORDER_NUMBER_MODAL)

    def get_ingredient_count(self, ingredient_locator):
        ingredient = self.find_element(ingredient_locator)
        if ingredient:
            try:
                counter = ingredient.find_element(*self.locators.INGREDIENT_COUNTER)
                return int(counter.text) if counter.text.isdigit() else 0
            except Exception:
                return 0
        return 0

    def wait_for_modal_close(self):
        return self.wait_for_element_invisible(self.locators.MODAL_TITLE)