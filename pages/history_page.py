# pages/history_page.py

from pages.base_page import BasePage
from pages.locators import HistoryPageLocators
from config import BASE_URL


class HistoryPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = BASE_URL + "account/order-history"
        self.locators = HistoryPageLocators()

    def open(self):
        self.open_page(self.url)

    def get_orders(self):
        return self.find_elements(self.locators.ORDER_LIST)