# Page Object для главной страницы (конструктор бургера).

import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Кликнуть 'Конструктор'")
    def click_constructor(self):
        # Переход в конструктор

        self._click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Кликнуть 'Лента заказов'")
    def click_order_feed(self):
        # Переход в ленту заказов

        self._click(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Кликнуть 'Личный кабинет'")
    def click_profile(self):
        # Переход в личный кабинет

        self._click(MainPageLocators.PROFILE_BUTTON)

    @allure.step("Кликнуть 'Войти в аккаунт'")
    def click_login_button(self):
        # Клик по кнопке входа на главной странице

        self._click(MainPageLocators.LOGIN_BUTTON)

    @allure.step("Кликнуть ингредиент (Краторная булка)")
    def click_ingredient(self):
        # Клик по ингредиенту для открытия модального окна

        self._click(MainPageLocators.BUN_KRA_TOR)

    @allure.step("Добавить булку в конструктор")
    def add_bun_to_burger(self):
        # Перетаскивание булки в конструктор

        self._drag_and_drop(MainPageLocators.BUN_FLUORESCENT, MainPageLocators.CONSTRUCTOR_AREA)

    @allure.step("Добавить ингредиент в конструктор")
    def add_ingredient_to_burger(self):
        # Перетаскивание ингредиента в конструктор

        self._drag_and_drop(MainPageLocators.FILLING_MEAT, MainPageLocators.CONSTRUCTOR_AREA)

    @allure.step("Кликнуть 'Оформить заказ'")
    def click_place_order(self):
        # Оформление заказа

        self._click(MainPageLocators.PLACE_ORDER_BUTTON)

    @allure.step("Получить значение каунтера ингредиента")
    def get_ingredient_count(self):
        # Получение количества ингредиентов в конструкторе

        text = self._get_text(MainPageLocators.INGREDIENT_COUNTER)
        return int(text) if text.isdigit() else 0

    @allure.step("Проверить, что открыта главная страница")
    def is_main_page_open(self):
        # Проверка, что мы на главной странице
        
        return self._is_visible(MainPageLocators.CONSTRUCTOR_HEADER)