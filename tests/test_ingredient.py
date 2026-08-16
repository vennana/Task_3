import pytest
import allure
import time
from pages.locators import ConstructorPageLocators


@allure.feature("Ингредиенты")
class TestIngredient:

    @allure.story("Модальное окно")
    @allure.title("Клик на ингредиент открывает модальное окно с деталями")
    def test_ingredient_modal_opens(self, driver, constructor_page):
        constructor_page.open()

        ingredients = constructor_page.find_elements(ConstructorPageLocators.INGREDIENT_ITEM)
        assert len(ingredients) > 0, "Нет ингредиентов на странице"

        ingredients[0].click()

        time.sleep(1)
        modal_title = constructor_page.find_element(ConstructorPageLocators.MODAL_TITLE)
        assert modal_title is not None, "Модальное окно с деталями ингредиента не открылось"
        assert "Детали ингредиента" in modal_title.text, "Не тот заголовок модального окна"

    @allure.story("Модальное окно")
    @allure.title("Модальное окно закрывается кликом по крестику")
    def test_ingredient_modal_closes(self, driver, constructor_page):
        constructor_page.open()

        ingredients = constructor_page.find_elements(ConstructorPageLocators.INGREDIENT_ITEM)
        assert len(ingredients) > 0, "Нет ингредиентов на странице"
        ingredients[0].click()

        time.sleep(1)
        modal = constructor_page.find_element(ConstructorPageLocators.MODAL_TITLE)
        assert modal is not None, "Модальное окно не появилось"

        # Ищем кнопку закрытия
        close_buttons = constructor_page.find_elements(ConstructorPageLocators.CLOSE_MODAL_BUTTON)
        assert len(close_buttons) > 0, "Кнопка закрытия не найдена"
        
        # Кликаем по первой кнопке закрытия (в модальном окне)
        close_buttons[0].click()

        time.sleep(1)
        result = not constructor_page.is_element_present(
            ConstructorPageLocators.MODAL_TITLE, timeout=2
        )
        assert result, "Модальное окно не закрылось"

    @allure.story("Счетчик ингредиента")
    @allure.title("При добавлении ингредиента в заказ, увеличивается каунтер данного ингредиента")
    def test_ingredient_counter_increases(self, driver, constructor_page):
        constructor_page.open()

        # Находим булку
        bun = constructor_page.find_element(ConstructorPageLocators.BUN_ITEM)
        assert bun is not None, "Булка не найдена"

        # Получаем текущий счетчик
        initial_count = constructor_page.get_ingredient_count(ConstructorPageLocators.BUN_ITEM)

        # Добавляем булку
        constructor_page.add_bun_to_order()
        time.sleep(1)

        # Проверяем, что счетчик увеличился
        new_count = constructor_page.get_ingredient_count(ConstructorPageLocators.BUN_ITEM)

        assert new_count > initial_count, f"Счетчик не увеличился: {initial_count} -> {new_count}"