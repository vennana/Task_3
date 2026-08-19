from config import BASE_URL
from pages.base_page import BasePage
from pages.locators import FeedPageLocators


class FeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = FeedPageLocators()

    def open(self):
        self.open_page(BASE_URL + "feed")

    def open_first_order(self):
        self.click(self.locators.ORDERS)

    def order_modal_is_visible(self):
        return self.find_element(self.locators.ORDER_MODAL).is_displayed()

    def order_number_is_in_feed(self, number):
        return self.wait_for_number_in_elements(self.locators.ORDER_NUMBERS, number)

    def get_completed_total(self):
        return int(self.find_element(self.locators.COMPLETED_TOTAL).text)

    def get_completed_today(self):
        return int(self.find_element(self.locators.COMPLETED_TODAY).text)

    def completed_total_increased(self, before):
        return self.wait.until(lambda _: self.get_completed_total() > before)

    def completed_today_increased(self, before):
        return self.wait.until(lambda _: self.get_completed_today() > before)

    def order_is_in_work(self, number):
        def order_is_found(_):
            numbers = [item.text.replace("#", "").strip() for item in self.find_elements(self.locators.ORDERS_IN_WORK)]
            return str(number) in numbers

        return self.wait.until(order_is_found)
