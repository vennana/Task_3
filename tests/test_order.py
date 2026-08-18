# tests/test_order.py

import pytest
import allure
from pages.locators import ConstructorPageLocators


@allure.feature("Заказы")
class TestOrder:

    @allure.story("Создание заказа")
    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_authorized_user_can_place_order(self, driver, constructor_page, login_page, api_client):
        email, password, name, access_token = api_client.create_test_user()
        assert email is not None, "Не удалось создать пользователя через API"

        login_page.open()
        login_page.login(email, password)
        assert login_page.wait_for_url_to_contain("/"), "Не удалось авторизоваться"

        constructor_page.open()
        constructor_page.add_bun_to_order()
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.SAUCE_ITEM)
        constructor_page.place_order()

        # Ждем появления модального окна с номером заказа
        constructor_page.wait_for_element_visible(ConstructorPageLocators.ORDER_NUMBER_MODAL, timeout=15)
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
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.SAUCE_ITEM)
        constructor_page.place_order()

        # Проверяем, что номер заказа НЕ появился
        # Ждем некоторое время, чтобы убедиться, что модалка не появилась
        import time
        time.sleep(2)

        order_modal = constructor_page.find_element(ConstructorPageLocators.ORDER_NUMBER_MODAL, timeout=2)

        # Если модалка с номером заказа появилась - значит заказ создан
        if order_modal is not None:
            pytest.fail("Неавторизованный пользователь смог оформить заказ")

        # Проверяем, что перекинуло на страницу логина или появилась модалка с входом
        is_login_page = "/login" in driver.current_url

        # Проверяем наличие модального окна с предложением войти
        login_modal = constructor_page.find_element((By.XPATH, "//h2[contains(text(), 'Вход')]"), timeout=3)

        assert is_login_page or login_modal is not None, \
            "Неавторизованному пользователю не показано предложение войти"