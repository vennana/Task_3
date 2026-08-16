import pytest
import allure
from pages.locators import LoginPageLocators

@allure.feature("Навигация")
class TestNavigation:

    @allure.story("Личный кабинет")
    @allure.title("Переход по клику на Личный кабинет для неавторизованного пользователя")
    def test_navigate_to_personal_account_unauthorized(self, driver, constructor_page):
        constructor_page.open()
        # Клик по ссылке Личный кабинет
        constructor_page.click_element(LoginPageLocators.ACCOUNT_LINK)
        # Должна открыться страница входа
        assert "/login" in driver.current_url

    @allure.story("Личный кабинет")
    @allure.title("Переход в Личный кабинет для авторизованного пользователя")
    def test_navigate_to_personal_account_authorized(self, driver, constructor_page, login_page, test_user):
        email, password, _ = test_user
        login_page.open()
        login_page.login(email, password)
        login_page.wait_for_url_to_contain("/")
        
        constructor_page.click_element(LoginPageLocators.ACCOUNT_LINK)
        constructor_page.wait_for_url_to_contain("/account")
        assert "/account" in driver.current_url

    @allure.story("Личный кабинет")
    @allure.title("Переход в раздел История заказов")
    def test_navigate_to_order_history(self, driver, account_page, login_page, test_user):
        email, password, _ = test_user
        login_page.open()
        login_page.login(email, password)
        login_page.wait_for_url_to_contain("/")
        
        account_page.open()
        account_page.wait_for_account_page()
        account_page.click_order_history()
        account_page.wait_for_url_to_contain("/order-history")
        assert "/order-history" in driver.current_url

    @allure.story("Личный кабинет")
    @allure.title("Выход из аккаунта")
    def test_logout(self, driver, account_page, login_page, test_user):
        email, password, _ = test_user
        login_page.open()
        login_page.login(email, password)
        login_page.wait_for_url_to_contain("/")
        
        account_page.open()
        account_page.wait_for_account_page()
        account_page.click_logout()
        
        # После выхода должен быть переход на страницу входа
        login_page.wait_for_url_to_contain("/login")
        assert "/login" in driver.current_url

    @allure.story("Конструктор")
    @allure.title("Переход по клику на Конструктор")
    def test_navigate_to_constructor(self, driver, constructor_page, login_page, test_user):
        email, password, _ = test_user
        login_page.open()
        login_page.login(email, password)
        login_page.wait_for_url_to_contain("/")
        
        # Переходим в личный кабинет
        constructor_page.click_element(LoginPageLocators.ACCOUNT_LINK)
        constructor_page.wait_for_url_to_contain("/account")
        
        # Кликаем на Конструктор
        constructor_page.click_constructor()
        constructor_page.wait_for_constructor_page()
        assert "/" in driver.current_url or "stellarburgers" in driver.current_url

    @allure.story("Лента заказов")
    @allure.title("Переход по клику на Лента заказов")
    def test_navigate_to_feed(self, driver, constructor_page):
        constructor_page.open()
        constructor_page.click_feed()
        constructor_page.wait_for_url_to_contain("/feed")
        assert "/feed" in driver.current_url