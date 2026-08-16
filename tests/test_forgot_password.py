# Тесты для проверки функциональности восстановления пароля.

import allure
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage

@allure.epic("Восстановление пароля")
class TestForgotPassword:

    @allure.title("Переход на страницу восстановления пароля по кнопке 'Восстановить пароль'")
    def test_click_forgot_password_link(self, driver, base_url):
        # Проверяет переход на страницу восстановления пароля

        login_page = LoginPage(driver)
        login_page.open(base_url)
        login_page.click_forgot_password()

        forgot_page = ForgotPasswordPage(driver)
        assert forgot_page.is_forgot_password_page_open()

    @allure.title("Ввод почты и клик по кнопке 'Восстановить'")
    def test_restore_password_input_email(self, driver, base_url, test_user):
        # Проверяет ввод почты и переход на страницу сброса пароля

        forgot_page = ForgotPasswordPage(driver)
        forgot_page.open(base_url)
        forgot_page.enter_email(test_user["email"])
        forgot_page.click_restore()

        assert forgot_page.is_reset_password_page_open()

    @allure.title("Клик по кнопке показать/скрыть пароль делает поле активным")
    def test_password_toggle_activates_field(self, driver, base_url):
        # Проверяет, что клик по иконке делает поле пароля активным
        
        forgot_page = ForgotPasswordPage(driver)
        forgot_page.open(base_url)
        forgot_page.enter_email("test@example.com")
        forgot_page.click_restore()
        forgot_page.click_password_toggle()

        assert forgot_page.is_password_field_active()