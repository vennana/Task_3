from config import BASE_URL
from pages.base_page import BasePage
from pages.locators import RegisterPageLocators


class RegisterPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = RegisterPageLocators()

    def open(self):
        self.open_page(BASE_URL + "register")

    def register(self, name, email, password):
        self.type_text(self.locators.NAME, name)
        self.type_text(self.locators.EMAIL, email)
        self.type_text(self.locators.PASSWORD, password)
        self.click(self.locators.REGISTER_BUTTON)
