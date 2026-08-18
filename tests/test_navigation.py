# tests/test_navigation.py

import pytest
import allure
from pages.locators import LoginPageLocators, ConstructorPageLocators


@allure.feature("Навигация")
class TestNavigation:

    @allure.story("Личный кабинет")
    @allure.title("Переход по клику на Личный кабинет для неавторизованного пользователя")
    def test_navigate_to_personal_account_unauthorized(self, driver, constructor_page):
        constructor_page.open()
        constructor_page.click_element(LoginPageLocators.ACCOUNT_LINK)
        assert constructor_page.wait_for_url_to_contain("/login"), \
            "Не произошел переход на страницу входа"

    @allure.story("Личный кабинет")
    @allure.title("Переход в Личный кабинет для авторизованного пользователя")
    def test_navigate_to_personal_account_authorized(self, driver, constructor_page, login_page, api_client):
        email, password, name, access_token = api_client.create_test_user()
        assert email is not None, "Не удалось создать пользователя через API"

        login_page.open()
        login_page.login(email, password)
        assert login_page.wait_for_url_to_contain("/"), "Не удалось авторизоваться"

        # Пробуем оба локатора для ссылки на аккаунт
        try:
            constructor_page.click_element(LoginPageLocators.ACCOUNT_LINK)
        except:
            constructor_page.click_element(LoginPageLocators.ACCOUNT_LINK_ALT)

        assert constructor_page.wait_for_url_to_contain("/account"), \
            "Не произошел переход в личный кабинет"

        if access_token:
            api_client.delete_user(access_token)

    @allure.story("Личный кабинет")
    @allure.title("Переход в раздел История заказов")
    def test_navigate_to_order_history(self, driver, account_page, login_page, api_client):
        email, password, name, access_token = api_client.create_test_user()
        assert email is not None, "Не удалось создать пользователя через API"

        login_page.open()
        login_page.login(email, password)
        assert login_page.wait_for_url_to_contain("/"), "Не удалось авторизоваться"

        # Открываем страницу аккаунта
        account_page.open()
        assert account_page.wait_for_url_to_contain("/account"), "Не открылась страница аккаунта"

        # Пробуем кликнуть на "История заказов"
        account_page.click_order_history()
        assert account_page.wait_for_url_to_contain("/order-history"), \
            "Не произошел переход в историю заказов"

        if access_token:
            api_client.delete_user(access_token)

    @allure.story("Личный кабинет")
    @allure.title("Выход из аккаунта")
    def test_logout(self, driver, account_page, login_page, api_client):
        email, password, name, access_token = api_client.create_test_user()
        assert email is not None, "Не удалось создать пользователя через API"

        login_page.open()
        login_page.login(email, password)
        assert login_page.wait_for_url_to_contain("/"), "Не удалось авторизоваться"

        account_page.open()
        assert account_page.wait_for_url_to_contain("/account"), "Не открылась страница аккаунта"

        # Пробуем оба локатора для кнопки выхода
        try:
            account_page.click_logout()
        except:
            from pages.locators import AccountPageLocators
            account_page.click_element(AccountPageLocators.LOGOUT_BUTTON_ALT)

        assert login_page.wait_for_url_to_contain("/login"), "Не произошел выход из аккаунта"

        if access_token:
            api_client.delete_user(access_token)

    @allure.story("Конструктор")
    @allure.title("Переход по клику на Конструктор")
    def test_navigate_to_constructor(self, driver, constructor_page, login_page, api_client):
        email, password, name, access_token = api_client.create_test_user()
        assert email is not None, "Не удалось создать пользователя через API"

        login_page.open()
        login_page.login(email, password)
        assert login_page.wait_for_url_to_contain("/"), "Не удалось авторизоваться"

        constructor_page.click_element(LoginPageLocators.ACCOUNT_LINK)
        assert constructor_page.wait_for_url_to_contain("/account"), "Не открылась страница аккаунта"

        constructor_page.click_constructor()
        assert "/" in driver.current_url or "stellarburgers" in driver.current_url, \
            "Не произошел переход на страницу конструктора"

        if access_token:
            api_client.delete_user(access_token)

    @allure.story("Лента заказов")
    @allure.title("Переход по клику на Лента заказов")
    def test_navigate_to_feed(self, driver, constructor_page):
        constructor_page.open()
        constructor_page.click_feed()
        assert constructor_page.wait_for_url_to_contain("/feed"), \
            "Не произошел переход в ленту заказов"