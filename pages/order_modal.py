# Page Object для модального окна заказа и ингредиента.

import allure
import re
from pages.base_page import BasePage
from locators.order_modal_locators import OrderModalLocators

class OrderModal(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Закрыть модальное окно по крестику")
    def close_by_cross(self):
        # Закрытие модального окна через крестик

        self._click(OrderModalLocators.CLOSE_BUTTON)

    @allure.step("Получить номер заказа")
    def get_order_number(self):
        # Получение номера заказа из модального окна

        text = self._get_text(OrderModalLocators.ORDER_NUMBER)
        numbers = re.findall(r'\d+', text)
        return int(numbers[0]) if numbers else None

    @allure.step("Получить название ингредиента")
    def get_ingredient_name(self):
        # Получение названия ингредиента в модалке

        return self._get_text(OrderModalLocators.INGREDIENT_NAME)

    @allure.step("Проверить, что модальное окно открыто")
    def is_modal_open(self):
        # Проверка, что модальное окно открыто

        return self._is_visible(OrderModalLocators.MODAL_WINDOW)

    @allure.step("Проверить, что модальное окно закрыто")
    def is_modal_closed(self):
        # Проверка, что модальное окно закрыто

        return not self._is_present(OrderModalLocators.MODAL_WINDOW, timeout=3)

    @allure.step("Дождаться открытия модального окна")
    def wait_for_modal_open(self):
        # Ожидание открытия модального окна
        
        self._wait_for_element(OrderModalLocators.MODAL_WINDOW)
        return self