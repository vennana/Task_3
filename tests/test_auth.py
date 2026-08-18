# tests/test_auth.py

import pytest
import allure
import random
from pages.locators import LoginPageLocators


@allure.feature("Авторизация и регистрация")
class TestAuth:

    @allure.story("Восстановление пароля")
    @allure.title("Проверка перехода на страницу восстановления пароля по кнопке")
    def test_forgot_password_link_navigation(self, driver, login_page):
        login_page.open()
        login_page.click_forgot_password_link()
        assert login_page.wait_for_url_to_contain("/forgot-password"), \
            "Страница восстановления пароля не открылась"

    @allure.story("Восстановление пароля")
    @allure.title("Проверка ввода почты и клика по кнопке Восстановить")
    def test_recover_password(self, driver, forgot_password_page):
        test_email = "test@example.com"
        forgot_password_page.open()
        forgot_password_page.send_keys_to_element(
            forgot_password_page.locators.EMAIL_INPUT, test_email
        )
        forgot_password_page.click_element(forgot_password_page.locators.RECOVER_BUTTON)
        assert forgot_password_page.wait_for_url_to_contain("/reset-password"), \
            "Не произошел переход на страницу сброса пароля"

    @allure.story("Восстановление пароля")
    @allure.title("Клик по кнопке показать/скрыть пароль делает поле активным")
    def test_show_password_toggles_active_state(self, driver, forgot_password_page):
        forgot_password_page.open()
        forgot_password_page.send_keys_to_element(
            forgot_password_page.locators.EMAIL_INPUT, "test@example.com"
        )
        forgot_password_page.click_element(forgot_password_page.locators.RECOVER_BUTTON)
        assert forgot_password_page.wait_for_url_to_contain("/reset-password"), \
            "Не произошел переход на страницу сброса пароля"

        forgot_password_page.send_keys_to_element(
            forgot_password_page.locators.PASSWORD_INPUT, "TestPassword"
        )
        forgot_password_page.click_element(forgot_password_page.locators.SHOW_PASSWORD_BUTTON)

        password_field = forgot_password_page.find_element(
            forgot_password_page.locators.PASSWORD_INPUT
        )
        assert password_field is not None, "Поле пароля не найдено"

        class_attribute = password_field.get_attribute("class")
        assert "input__textfield" in class_attribute, "Поле пароля не активно"

    @allure.story("Регистрация")
    @allure.title("Успешная регистрация нового пользователя")
    def test_successful_registration(self, driver, register_page):
        email = f"test_user_{random.randint(100000, 999999)}@example.com"
        password = "Password123!"
        name = "Test User"

        register_page.open()
        register_page.register(name, email, password)

        assert register_page.wait_for_url_to_contain("/login"), \
            "Не произошел переход на страницу входа после регистрации"

    @allure.story("Авторизация")
    @allure.title("Успешная авторизация зарегистрированного пользователя")
    def test_successful_login(self, driver, login_page, api_client):
        email, password, name, access_token = api_client.create_test_user()
        assert email is not None, "Не удалось создать пользователя через API"

        login_page.open()
        login_page.login(email, password)

        assert login_page.wait_for_url_to_contain("/"), \
            "Не произошел переход на главную страницу после входа"

        if access_token:
            api_client.delete_user(access_token)