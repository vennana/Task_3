# Тесты для проверки личного кабинета.

import allure
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.profile_page import ProfilePage

@allure.epic("Личный кабинет")
class TestProfile:

    @allure.title("Переход по клику на 'Личный кабинет'")
    def test_click_profile_button(self, driver, base_url):
        # Проверяет переход на страницу входа при клике на 'Личный кабинет' без авторизации

        main_page = MainPage(driver)
        main_page.open_url(base_url)
        main_page.click_profile()

        login_page = LoginPage(driver)
        assert login_page.is_login_page_open()

    @allure.title("Переход в раздел 'История заказов'")
    def test_go_to_order_history(self, driver, base_url, test_user):
        # Проверяет переход в раздел 'История заказов'

        login_page = LoginPage(driver)
        login_page.open(base_url)
        login_page.login(test_user["email"], test_user["password"])

        main_page = MainPage(driver)
        main_page.click_profile()

        profile_page = ProfilePage(driver)
        profile_page.go_to_order_history()

        assert profile_page.is_order_history_open()

    @allure.title("Выход из аккаунта")
    def test_logout(self, driver, base_url, test_user):
        # Проверяет выход из аккаунта
        
        login_page = LoginPage(driver)
        login_page.open(base_url)
        login_page.login(test_user["email"], test_user["password"])

        main_page = MainPage(driver)
        main_page.click_profile()

        profile_page = ProfilePage(driver)
        profile_page.click_logout()

        assert login_page.is_login_page_open()