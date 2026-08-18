# pages/account_page.py

from pages.base_page import BasePage
from pages.locators import AccountPageLocators
from config import BASE_URL


class AccountPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = BASE_URL + "account"
        self.locators = AccountPageLocators()

    def open(self):
        self.open_page(self.url)

    def click_order_history(self):
        self.click_element(self.locators.ORDER_HISTORY_LINK)

    def click_logout(self):
        self.click_element(self.locators.LOGOUT_BUTTON)

    def wait_for_account_page(self):
        return self.wait_for_url_to_contain("/account")