import pytest
import allure
from pages.locators import ConstructorPageLocators

@allure.feature("Ингредиенты")
class TestIngredient:

    @allure.story("Модальное окно")
    @allure.title("Клик на ингредиент открывает модальное окно с деталями")
    def test_ingredient_modal_opens(self, driver, constructor_page):
        constructor_page.open()
        
        # Кликаем на первый ингредиент (булка)
        ingredient_locator = ConstructorPageLocators.BUN_ITEM
        constructor_page.click_on_ingredient(ingredient_locator)
        
        # Проверяем, что модальное окно появилось (по наличию заголовка или элемента)
        modal_title = constructor_page.find_element(ConstructorPageLocators.MODAL_TITLE)
        assert modal_title.is_displayed()

    @allure.story("Модальное окно")
    @allure.title("Модальное окно закрывается кликом по крестику")
    def test_ingredient_modal_closes(self, driver, constructor_page):
        constructor_page.open()
        
        # Открываем модальное окно
        ingredient_locator = ConstructorPageLocators.BUN_ITEM
        constructor_page.click_on_ingredient(ingredient_locator)
        constructor_page.wait_for_element_visible(ConstructorPageLocators.CLOSE_MODAL_BUTTON)
        
        # Закрываем модальное окно
        constructor_page.close_ingredient_modal()
        
        # Проверяем, что модальное окно закрылось
        assert not constructor_page.is_element_present(ConstructorPageLocators.MODAL_TITLE, timeout=2)

    @allure.story("Счетчик ингредиента")
    @allure.title("При добавлении ингредиента в заказ, увеличивается каунтер данного ингредиента")
    def test_ingredient_counter_increases(self, driver, constructor_page):
        constructor_page.open()
        
        # Запоминаем текущий счетчик для ингредиента
        ingredient_locator = ConstructorPageLocators.BUN_ITEM
        initial_counter = constructor_page.get_ingredient_counter(ingredient_locator)
        
        # Добавляем ингредиент в заказ
        constructor_page.add_ingredient_to_order(ingredient_locator)
        
        # Проверяем, что счетчик увеличился
        new_counter = constructor_page.get_ingredient_counter(ingredient_locator)
        assert int(new_counter) > int(initial_counter)