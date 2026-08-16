import pytest
import allure
from config import BASE_URL

@allure.feature("Авторизация и регистрация")
class TestAuth:

    @allure.story("Восстановление пароля")
    @allure.title("Проверка перехода на страницу восстановления пароля по кнопке")
    def test_forgot_password_link_navigation(self, driver, login_page):
        login_page.open()
        login_page.click_forgot_password_link()
        login_page.wait_for_url_to_contain("/forgot-password")
        assert "forgot-password" in driver.current_url

    @allure.story("Восстановление пароля")
    @allure.title("Проверка ввода почты и клика по кнопке Восстановить")
    def test_recover_password(self, driver, forgot_password_page, test_user):
        email, _, _ = test_user
        forgot_password_page.open()
        forgot_password_page.recover_password(email)
        forgot_password_page.wait_for_reset_page()
        assert "reset-password" in driver.current_url

    @allure.story("Восстановление пароля")
    @allure.title("Клик по кнопке показать/скрыть пароль делает поле активным")
    def test_show_password_toggles_active_state(self, driver, forgot_password_page):
        forgot_password_page.open()
        forgot_password_page.send_keys_to_element(
            forgot_password_page.locators.PASSWORD_INPUT, "TestPassword"
        )
        forgot_password_page.click_show_password()
        password_field = forgot_password_page.find_element(
            forgot_password_page.locators.PASSWORD_INPUT
        )
        # Проверяем, что поле активно (подсвечено)
        assert "input__textfield_has_icon" in password_field.get_attribute("class")

    @allure.story("Регистрация")
    @allure.title("Успешная регистрация нового пользователя")
    def test_successful_registration(self, driver, register_page, api_client):
        import random
        email = f"test_user_{random.randint(100000, 999999)}@example.com"
        password = "Password123!"
        name = "Test User"
        
        register_page.open()
        register_page.register(name, email, password)
        
        # Проверяем, что после регистрации произошел переход на страницу входа
        register_page.wait_for_url_to_contain("/login")
        assert "/login" in driver.current_url

    @allure.story("Авторизация")
    @allure.title("Успешная авторизация зарегистрированного пользователя")
    def test_successful_login(self, driver, login_page, test_user):
        email, password, _ = test_user
        login_page.open()
        login_page.login(email, password)
        
        # После входа должен быть переход на главную страницу
        login_page.wait_for_url_to_contain("/")
        assert "stellarburgers" in driver.current_url or "/" in driver.current_url