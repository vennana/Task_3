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

    def is_password_field_active(self):
        return self.find_element(self.locators.PASSWORD_INPUT).get_attribute("class") == "input__textfield text_type_main-default input__textfield_type_password input__textfield_has_icon input__textfield_has_placeholder"

    def wait_for_password_field_visible(self):
        self.wait_for_element_visible(self.locators.PASSWORD_INPUT)

    def wait_for_reset_page(self):
        self.wait_for_url_to_contain("/reset-password")