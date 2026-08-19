from config import BASE_URL
from pages.base_page import BasePage
from pages.locators import HeaderLocators, LoginPageLocators


class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = LoginPageLocators()

    def open(self):
        self.open_page(BASE_URL + "login")

    def login(self, email, password):
        self.type_text(self.locators.EMAIL, email)
        self.type_text(self.locators.PASSWORD, password)
        self.click(self.locators.LOGIN_BUTTON)

    def open_forgot_password(self):
        self.click(self.locators.FORGOT_PASSWORD_LINK)

    def is_logged_in(self):
        return self.find_element(HeaderLocators.ACCOUNT).is_displayed()
