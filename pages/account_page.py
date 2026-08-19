from config import BASE_URL
from pages.base_page import BasePage
from pages.locators import AccountPageLocators, HeaderLocators


class AccountPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = AccountPageLocators()

    def open(self):
        self.open_page(BASE_URL + "account")

    def open_order_history(self):
        self.click(self.locators.ORDER_HISTORY)

    def logout(self):
        self.click(self.locators.LOGOUT)

    def open_constructor(self):
        self.click(HeaderLocators.CONSTRUCTOR)
