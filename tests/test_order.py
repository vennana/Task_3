import pytest
import allure
from pages.locators import ConstructorPageLocators

@allure.feature("Заказы")
class TestOrder:

    @allure.story("Создание заказа")
    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_authorized_user_can_place_order(self, driver, constructor_page, login_page, test_user):
        email, password, _ = test_user
        login_page.open()
        login_page.login(email, password)
        login_page.wait_for_url_to_contain("/")
        
        # Добавляем ингредиенты в заказ (булку и начинку/соус)
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.BUN_ITEM)
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.SAUCE_ITEM)
        
        # Оформляем заказ
        constructor_page.place_order()
        
        # Проверяем, что появилось модальное окно с номером заказа
        assert constructor_page.is_order_modal_visible()
        
        # Получаем номер заказа и проверяем, что он существует
        order_number = constructor_page.get_order_number()
        assert order_number is not None and order_number != ""
        
        # Закрываем модальное окно
        constructor_page.close_order_modal()

    @allure.story("Создание заказа")
    @allure.title("Неавторизованный пользователь не может оформить заказ")
    def test_unauthorized_user_cannot_place_order(self, driver, constructor_page):
        constructor_page.open()
        
        # Добавляем ингредиент
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.BUN_ITEM)
        
        # Пытаемся оформить заказ
        constructor_page.place_order()
        
        # Должен произойти переход на страницу входа
        constructor_page.wait_for_url_to_contain("/login")
        assert "/login" in driver.current_url