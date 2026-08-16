# Тесты для проверки основного функционала приложения.

import allure
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.order_modal import OrderModal
from pages.order_feed_page import OrderFeedPage


@allure.epic("Основной функционал")
class TestMainFunctionality:

    @allure.title("Переход по клику на 'Конструктор'")
    def test_click_constructor(self, driver, base_url):
        # Проверяет переход в конструктор

        main_page = MainPage(driver)
        main_page.open_url(base_url)
        main_page.click_order_feed()
        main_page.click_constructor()

        assert main_page.is_main_page_open()

    @allure.title("Переход по клику на 'Лента заказов'")
    def test_click_order_feed(self, driver, base_url):
        # Проверяет переход в ленту заказов

        main_page = MainPage(driver)
        main_page.open_url(base_url)
        main_page.click_order_feed()

        order_feed_page = OrderFeedPage(driver)
        assert order_feed_page.is_order_feed_open()

    @allure.title("Клик на ингредиент открывает всплывающее окно с деталями")
    def test_ingredient_modal_opens(self, driver, base_url):
        # Проверяет открытие модального окна при клике на ингредиент

        main_page = MainPage(driver)
        main_page.open_url(base_url)
        main_page.click_ingredient()

        order_modal = OrderModal(driver)
        assert order_modal.is_modal_open()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_ingredient_modal_closes_by_cross(self, driver, base_url):
        # Проверяет закрытие модального окна по крестику

        main_page = MainPage(driver)
        main_page.open_url(base_url)
        main_page.click_ingredient()

        order_modal = OrderModal(driver)
        order_modal.close_by_cross()

        assert order_modal.is_modal_closed()

    @allure.title("При добавлении ингредиента увеличивается каунтер")
    def test_ingredient_counter_increases(self, driver, base_url):
        # Проверяет увеличение каунтера при добавлении ингредиента

        main_page = MainPage(driver)
        main_page.open_url(base_url)

        initial_count = main_page.get_ingredient_count()
        main_page.add_ingredient_to_burger()
        current_count = main_page.get_ingredient_count()

        assert current_count > initial_count

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_authorized_user_can_place_order(self, driver, base_url, test_user):
        # Проверяет возможность оформления заказа авторизованным пользователем
        
        login_page = LoginPage(driver)
        login_page.open(base_url)
        login_page.login(test_user["email"], test_user["password"])

        main_page = MainPage(driver)
        main_page.add_bun_to_burger()
        main_page.add_ingredient_to_burger()
        main_page.click_place_order()

        order_modal = OrderModal(driver)
        order_modal.wait_for_modal_open()
        order_number = order_modal.get_order_number()

        assert order_number is not None