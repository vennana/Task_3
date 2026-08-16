from pages.base_page import BasePage
from pages.locators import HistoryPageLocators
from config import BASE_URL

class HistoryPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = BASE_URL + "account/order-history"
        self.locators = HistoryPageLocators()

    def open(self):
        self.driver.get(self.url)

    def get_first_order_number(self):
        return self.get_text(self.locators.FIRST_ORDER)

    def get_orders(self):
        return self.find_elements(self.locators.ORDER_LIST)

    def wait_for_history_page(self):
        self.wait_for_url_to_contain("/order-history")