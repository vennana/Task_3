# Page Object для страницы входа.

import allure
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Открыть страницу входа")
    def open(self, base_url):
        # Открывает страницу входа

        self.open_url(f"{base_url}/login")

    @allure.step("Ввести email")
    def enter_email(self, email):
        # Ввод email в поле

        self._input_text(LoginPageLocators.EMAIL_INPUT, email)

    @allure.step("Ввести пароль")
    def enter_password(self, password):
        # Ввод пароля в поле

        self._input_text(LoginPageLocators.PASSWORD_INPUT, password)

    @allure.step("Кликнуть 'Войти'")
    def click_login(self):
        # Клик по кнопке входа

        self._click(LoginPageLocators.LOGIN_BUTTON)

    @allure.step("Кликнуть 'Восстановить пароль'")
    def click_forgot_password(self):
        # Переход на страницу восстановления пароля

        self._click(LoginPageLocators.FORGOT_PASSWORD_LINK)

    @allure.step("Выполнить вход")
    def login(self, email, password):
        # Полный процесс авторизации

        self.enter_email(email)
        self.enter_password(password)
        self.click_login()

    @allure.step("Проверить, что открыта страница входа")
    def is_login_page_open(self):
        # Проверка, что мы на странице входа
        
        return self._is_visible(LoginPageLocators.LOGIN_HEADER)