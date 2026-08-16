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
        self.driver.get(self.url)

    def click_constructor(self):
        self.driver.get(BASE_URL)

    def click_feed(self):
        self.click_element(self.locators.FEED_LINK)  # Добавить локатор

    def click_on_ingredient(self, ingredient_locator):
        self.click_element(ingredient_locator)

    def get_ingredient_counter(self, ingredient_locator):
        # Находим родителя ингредиента и ищем внутри счетчик
        ingredient = self.find_element(ingredient_locator)
        return ingredient.find_element(*self.locators.INGREDIENT_COUNTER).text

    def add_ingredient_to_order(self, ingredient_locator):
        self.click_element(ingredient_locator)
        # Ждем появления модального окна
        self.wait_for_element_visible(self.locators.ADD_INGREDIENT_BUTTON)
        self.click_element(self.locators.ADD_INGREDIENT_BUTTON)

    def place_order(self):
        self.click_element(self.locators.ORDER_BUTTON)

    def get_order_number(self):
        return self.get_text(self.locators.ORDER_NUMBER_MODAL)

    def close_order_modal(self):
        self.click_element(self.locators.CLOSE_MODAL_BUTTON)

    def close_ingredient_modal(self):
        self.click_element(self.locators.CLOSE_MODAL_BUTTON)

    def is_order_modal_visible(self):
        return self.is_element_present(self.locators.ORDER_NUMBER_MODAL)

    def wait_for_constructor_page(self):
        self.wait_for_url_to_contain("/")