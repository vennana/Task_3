from pages.base_page import BasePage
from pages.locators import FeedPageLocators
from config import BASE_URL

class FeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = BASE_URL + "feed"
        self.locators = FeedPageLocators()

    def open(self):
        self.driver.get(self.url)

    def click_on_first_order(self):
        self.click_element(self.locators.FIRST_ORDER)

    def is_order_modal_open(self):
        return self.is_element_present(self.locators.ORDER_MODAL)

    def get_order_numbers_from_feed(self):
        elements = self.find_elements(self.locators.ORDER_NUMBER_IN_FEED)
        return [el.text for el in elements]

    def get_completed_total(self):
        return self.get_text(self.locators.COMPLETED_TOTAL)

    def get_completed_today(self):
        return self.get_text(self.locators.COMPLETED_TODAY)

    def get_orders_in_work(self):
        return self.find_elements(self.locators.ORDERS_IN_WORK)

    def wait_for_feed_page(self):
        self.wait_for_url_to_contain("/feed")