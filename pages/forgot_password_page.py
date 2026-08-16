from pages.base_page import BasePage
from pages.locators import ForgotPasswordPageLocators
from config import BASE_URL


class ForgotPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = BASE_URL + "forgot-password"
        self.locators = ForgotPasswordPageLocators()

    def open(self):
        self.driver.get(self.url)

    def recover_password(self, email):
        self.send_keys_to_element(self.locators.EMAIL_INPUT, email)
        self.click_element(self.locators.RECOVER_BUTTON)

    def click_show_password(self):
        self.click_element(self.locators.SHOW_PASSWORD_BUTTON)