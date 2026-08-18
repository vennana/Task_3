# tests/test_ingredient.py

import pytest
import allure
from pages.locators import ConstructorPageLocators


@allure.feature("Ингредиенты")
class TestIngredient:

    @allure.story("Модальное окно")
    @allure.title("Клик на ингредиент открывает модальное окно с деталями")
    def test_ingredient_modal_opens(self, driver, constructor_page):
        constructor_page.open()
        constructor_page.click_element(ConstructorPageLocators.INGREDIENT_ITEM)

        modal_title = constructor_page.find_element(ConstructorPageLocators.MODAL_TITLE)
        assert modal_title is not None, "Модальное окно с деталями ингредиента не открылось"
        assert "Детали ингредиента" in modal_title.text, "Не тот заголовок модального окна"

    @allure.story("Модальное окно")
    @allure.title("Модальное окно закрывается кликом по крестику")
    def test_ingredient_modal_closes(self, driver, constructor_page):
        constructor_page.open()
        constructor_page.click_element(ConstructorPageLocators.INGREDIENT_ITEM)

        constructor_page.wait_for_element_visible(ConstructorPageLocators.MODAL_TITLE)
        constructor_page.click_element(ConstructorPageLocators.CLOSE_MODAL_BUTTON)

        assert constructor_page.wait_for_element_invisible(ConstructorPageLocators.MODAL_TITLE), \
            "Модальное окно не закрылось"

    @allure.story("Счетчик ингредиента")
    @allure.title("При добавлении ингредиента в заказ, увеличивается каунтер данного ингредиента")
    def test_ingredient_counter_increases(self, driver, constructor_page):
        constructor_page.open()

        # Получаем начальный счетчик
        initial_count = constructor_page.get_ingredient_count(ConstructorPageLocators.BUN_ITEM)

        # Добавляем булку - кликаем на неё и закрываем модалку
        bun = constructor_page.find_element(ConstructorPageLocators.BUN_ITEM)
        assert bun is not None, "Булка не найдена"
        bun.click()
        constructor_page.wait_for_element_visible(ConstructorPageLocators.MODAL_TITLE)
        constructor_page.click_element(ConstructorPageLocators.CLOSE_MODAL_BUTTON)

        # Ждем обновления счетчика
        constructor_page.wait_for_element_visible(ConstructorPageLocators.INGREDIENT_COUNTER)

        # Получаем новый счетчик
        new_count = constructor_page.get_ingredient_count(ConstructorPageLocators.BUN_ITEM)

        assert new_count > initial_count, f"Счетчик не увеличился: {initial_count} -> {new_count}"