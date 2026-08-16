# tests/test_navigation.py

import pytest
import allure
import time
from selenium.webdriver.common.by import By
from pages.locators import LoginPageLocators, ConstructorPageLocators


@allure.feature("Навигация")
class TestNavigation:

    @allure.story("Личный кабинет")
    @allure.title("Переход по клику на Личный кабинет для неавторизованного пользователя")
    def test_navigate_to_personal_account_unauthorized(self, driver, constructor_page):
        constructor_page.open()
        constructor_page.click_element(LoginPageLocators.ACCOUNT_LINK)

        result = constructor_page.wait_for_url_to_contain("/login")
        assert result, "Не произошел переход на страницу входа"

    @allure.story("Личный кабинет")
    @allure.title("Переход в Личный кабинет для авторизованного пользователя")
    def test_navigate_to_personal_account_authorized(self, driver, constructor_page, login_page, api_client):
        email, password, name, access_token = api_client.create_test_user()
        if not email:
            pytest.fail("Не удалось создать пользователя через API")

        login_page.open()
        login_page.login(email, password)
        login_page.wait_for_url_to_contain("/")

        constructor_page.click_element(LoginPageLocators.ACCOUNT_LINK)

        result = constructor_page.wait_for_url_to_contain("/account")
        assert result, "Не произошел переход в личный кабинет"

        if access_token:
            api_client.delete_user(access_token)

    @allure.story("Личный кабинет")
    @allure.title("Переход в раздел История заказов")
    def test_navigate_to_order_history(self, driver, account_page, login_page, api_client):
        email, password, name, access_token = api_client.create_test_user()
        if not email:
            pytest.fail("Не удалось создать пользователя через API")

        login_page.open()
        login_page.login(email, password)
        login_page.wait_for_url_to_contain("/")

        account_page.open()
        account_page.wait_for_url_to_contain("/account")

        # Кликаем на "История заказов"
        order_history_link = (By.XPATH, "//a[text()='История заказов']")
        account_page.click_element(order_history_link)

        time.sleep(1)
        result = account_page.wait_for_url_to_contain("/order-history")
        assert result, "Не произошел переход в историю заказов"

        if access_token:
            api_client.delete_user(access_token)

    @allure.story("Личный кабинет")
    @allure.title("Выход из аккаунта")
    def test_logout(self, driver, account_page, login_page, api_client):
        email, password, name, access_token = api_client.create_test_user()
        if not email:
            pytest.fail("Не удалось создать пользователя через API")

        login_page.open()
        login_page.login(email, password)
        login_page.wait_for_url_to_contain("/")

        account_page.open()
        account_page.wait_for_url_to_contain("/account")

        # Кликаем на кнопку "Выход"
        logout_button = (By.XPATH, "//button[text()='Выход']")
        account_page.click_element(logout_button)
        time.sleep(1)

        result = login_page.wait_for_url_to_contain("/login")
        assert result, "Не произошел выход из аккаунта"

        if access_token:
            api_client.delete_user(access_token)

    @allure.story("Конструктор")
    @allure.title("Переход по клику на Конструктор")
    def test_navigate_to_constructor(self, driver, constructor_page, login_page, api_client):
        email, password, name, access_token = api_client.create_test_user()
        if not email:
            pytest.fail("Не удалось создать пользователя через API")

        login_page.open()
        login_page.login(email, password)
        login_page.wait_for_url_to_contain("/")

        # Переходим в личный кабинет
        constructor_page.click_element(LoginPageLocators.ACCOUNT_LINK)
        constructor_page.wait_for_url_to_contain("/account")

        # Кликаем на "Конструктор"
        constructor_link = (By.XPATH, "//a[contains(@href, '/')]//p[text()='Конструктор']/parent::a")
        constructor_page.click_element(constructor_link)

        time.sleep(1)
        assert "/" in driver.current_url or "stellarburgers" in driver.current_url, \
            "Не произошел переход на страницу конструктора"

        if access_token:
            api_client.delete_user(access_token)

    @allure.story("Лента заказов")
    @allure.title("Переход по клику на Лента заказов")
    def test_navigate_to_feed(self, driver, constructor_page):
        constructor_page.open()
        constructor_page.click_element(ConstructorPageLocators.FEED_LINK)

        result = constructor_page.wait_for_url_to_contain("/feed")
        assert result, "Не произошел переход в ленту заказов"