from pages.base_page import BasePage
from pages.locators import RegisterPageLocators
from config import BASE_URL

class RegisterPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = BASE_URL + "register"
        self.locators = RegisterPageLocators()

    def open(self):
        self.driver.get(self.url)

    def register(self, name, email, password):
        self.send_keys_to_element(self.locators.NAME_INPUT, name)
        self.send_keys_to_element(self.locators.EMAIL_INPUT, email)
        self.send_keys_to_element(self.locators.PASSWORD_INPUT, password)
        self.click_element(self.locators.REGISTER_BUTTON)

    def click_login_link(self):
        self.click_element(self.locators.LOGIN_LINK)

    def wait_for_register_page(self):
        self.wait_for_url_to_contain("/register")