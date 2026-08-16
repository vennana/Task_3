# pages/constructor_page.py

import time
from pages.base_page import BasePage
from pages.locators import ConstructorPageLocators
from config import BASE_URL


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
        self.click_element(self.locators.FEED_LINK)

    def add_bun_to_order(self):
        bun = self.find_element(self.locators.BUN_ITEM)
        if bun:
            bun.click()
            time.sleep(1)
            close_buttons = self.find_elements(self.locators.CLOSE_MODAL_BUTTON)
            if close_buttons:
                close_buttons[0].click()
                time.sleep(1)
            return True
        return False

    def add_ingredient_to_order(self, ingredient_locator):
        ingredient = self.find_element(ingredient_locator)
        if ingredient:
            ingredient.click()
            time.sleep(1)
            close_buttons = self.find_elements(self.locators.CLOSE_MODAL_BUTTON)
            if close_buttons:
                close_buttons[0].click()
                time.sleep(1)
            return True
        return False

    def place_order(self):
        order_button = self.find_element(self.locators.ORDER_BUTTON)
        if order_button:
            order_button.click()

    def get_order_number(self):
        order_modal = self.find_element(self.locators.ORDER_NUMBER_MODAL)
        return order_modal.text if order_modal else ""

    def close_order_modal(self):
        close_buttons = self.find_elements(self.locators.CLOSE_MODAL_BUTTON)
        if close_buttons:
            close_buttons[0].click()

    def is_order_modal_visible(self):
        return self.is_element_present(self.locators.ORDER_NUMBER_MODAL)

    def get_ingredient_count(self, ingredient_locator):
        ingredient = self.find_element(ingredient_locator)
        if ingredient:
            counter = ingredient.find_element(*self.locators.INGREDIENT_COUNTER)
            return int(counter.text) if counter.text.isdigit() else 0
        return 0