from config import BASE_URL
from pages.base_page import BasePage
from pages.locators import HistoryPageLocators


class HistoryPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = HistoryPageLocators()

    def open(self):
        self.open_page(BASE_URL + "account/order-history")

    def has_orders(self):
        return len(self.find_elements(self.locators.ORDERS)) > 0
