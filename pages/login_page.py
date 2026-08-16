from pages.base_page import BasePage
from pages.locators import LoginPageLocators
from config import BASE_URL

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = BASE_URL + "login"
        self.locators = LoginPageLocators()

    def open(self):
        self.driver.get(self.url)

    def login(self, email, password):
        self.send_keys_to_element(self.locators.EMAIL_INPUT, email)
        self.send_keys_to_element(self.locators.PASSWORD_INPUT, password)
        self.click_element(self.locators.LOGIN_BUTTON)

    def click_register_link(self):
        self.click_element(self.locators.REGISTER_LINK)

    def click_forgot_password_link(self):
        self.click_element(self.locators.FORGOT_PASSWORD_LINK)

    def is_login_button_present(self):
        return self.is_element_present(self.locators.LOGIN_BUTTON)

    def wait_for_login_page(self):
        self.wait_for_url_to_contain("/login")