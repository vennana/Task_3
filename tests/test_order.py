# tests/test_order.py

import pytest
import allure
import time
from pages.locators import ConstructorPageLocators


@allure.feature("Заказы")
class TestOrder:

    @allure.story("Создание заказа")
    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_authorized_user_can_place_order(self, driver, constructor_page, login_page, api_client):
        email, password, name, access_token = api_client.create_test_user()
        if not email:
            pytest.fail("Не удалось создать пользователя через API")

        login_page.open()
        login_page.login(email, password)
        login_page.wait_for_url_to_contain("/")

        constructor_page.add_bun_to_order()
        time.sleep(1)

        constructor_page.add_ingredient_to_order(ConstructorPageLocators.SAUCE_ITEM)
        time.sleep(1)

        constructor_page.place_order()
        time.sleep(3)

        order_modal = constructor_page.find_element(ConstructorPageLocators.ORDER_NUMBER_MODAL)
        assert order_modal is not None, "Модальное окно с номером заказа не появилось"

        order_number = order_modal.text
        assert order_number and order_number != "", "Номер заказа пустой"

        if access_token:
            api_client.delete_user(access_token)

    @allure.story("Создание заказа")
    @allure.title("Неавторизованный пользователь не может оформить заказ")
    def test_unauthorized_user_cannot_place_order(self, driver, constructor_page):
        constructor_page.open()

        constructor_page.add_bun_to_order()
        time.sleep(1)

        constructor_page.add_ingredient_to_order(ConstructorPageLocators.SAUCE_ITEM)
        time.sleep(1)

        constructor_page.place_order()
        time.sleep(3)

        order_modal = constructor_page.find_element(ConstructorPageLocators.ORDER_NUMBER_MODAL)

        if order_modal:
            pytest.fail("Неавторизованный пользователь смог оформить заказ")

        is_login_page = "/login" in driver.current_url

        assert is_login_page, "Неавторизованному пользователю не показано предложение войти"