from config import BASE_URL
from pages.base_page import BasePage
from pages.locators import ForgotPasswordPageLocators


class ForgotPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = ForgotPasswordPageLocators()

    def open(self):
        self.open_page(BASE_URL + "forgot-password")

    def recover_password(self, email):
        self.type_text(self.locators.EMAIL, email)
        self.click(self.locators.RECOVER_BUTTON)

    def enter_password(self, password):
        self.type_text(self.locators.PASSWORD, password)

    def show_password(self):
        self.click(self.locators.SHOW_PASSWORD)

    def password_type_is_text(self):
        return self.find_element(self.locators.PASSWORD).get_attribute("type") == "text"
