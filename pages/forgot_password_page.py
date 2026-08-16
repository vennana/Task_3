# Page Object для страницы восстановления пароля.

import allure
from pages.base_page import BasePage
from locators.forgot_password_page_locators import ForgotPasswordPageLocators

class ForgotPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Открыть страницу восстановления пароля")
    def open(self, base_url):
        # Открывает страницу восстановления пароля

        self.open_url(f"{base_url}/forgot-password")

    @allure.step("Ввести email")
    def enter_email(self, email):
        # Ввод email для восстановления

        self._input_text(ForgotPasswordPageLocators.EMAIL_INPUT, email)

    @allure.step("Кликнуть 'Восстановить'")
    def click_restore(self):
        # Клик по кнопке восстановления

        self._click(ForgotPasswordPageLocators.RESTORE_BUTTON)

    @allure.step("Кликнуть по иконке показа/скрытия пароля")
    def click_password_toggle(self):
        # Клик по иконке для показа/скрытия пароля

        self._click(ForgotPasswordPageLocators.PASSWORD_TOGGLE_ICON)

    @allure.step("Проверить, что открыта страница восстановления")
    def is_forgot_password_page_open(self):
        # Проверка, что мы на странице восстановления

        return self._is_visible(ForgotPasswordPageLocators.HEADER_TEXT)

    @allure.step("Проверить, что открыта страница сброса пароля")
    def is_reset_password_page_open(self):
        # Проверка, что мы на странице сброса пароля

        return self._is_visible(ForgotPasswordPageLocators.NEW_PASSWORD_INPUT)

    @allure.step("Проверить, что поле пароля активно")
    def is_password_field_active(self):
        # Проверка, что поле пароля подсвечено (активно)
        
        return self._is_visible(ForgotPasswordPageLocators.PASSWORD_FIELD_ACTIVE)