# Тесты для проверки ленты заказов.

import allure
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.order_feed_page import OrderFeedPage
from pages.order_modal import OrderModal
from pages.profile_page import ProfilePage


@allure.epic("Лента заказов")
class TestOrderFeed:

    @allure.title("Клик на заказ открывает всплывающее окно с деталями")
    def test_click_order_opens_modal(self, driver, base_url):
        # Проверяет открытие модального окна при клике на заказ в ленте

        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open(base_url)
        order_feed_page.click_first_order()

        order_modal = OrderModal(driver)
        assert order_modal.is_modal_open()

    @allure.title("Заказы из истории отображаются в ленте")
    def test_user_orders_appear_in_feed(self, driver, base_url, test_user):
        # Проверяет, что заказы из истории отображаются в ленте

        login_page = LoginPage(driver)
        login_page.open(base_url)
        login_page.login(test_user["email"], test_user["password"])

        main_page = MainPage(driver)
        main_page.add_bun_to_burger()
        main_page.add_ingredient_to_burger()
        main_page.click_place_order()

        order_modal = OrderModal(driver)
        order_modal.wait_for_modal_open()
        order_number = str(order_modal.get_order_number())
        order_modal.close_by_cross()

        main_page.click_profile()
        profile_page = ProfilePage(driver)
        profile_page.go_to_order_history()

        main_page.click_order_feed()
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.refresh()

        assert order_feed_page.is_order_in_feed(order_number)

    @allure.title("При создании заказа счетчик 'Выполнено за всё время' увеличивается")
    def test_total_orders_counter_increases(self, driver, base_url, test_user):
        # Проверяет увеличение счетчика 'Выполнено за всё время'

        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open(base_url)
        initial_total = order_feed_page.get_total_orders_count()

        login_page = LoginPage(driver)
        login_page.open(base_url)
        login_page.login(test_user["email"], test_user["password"])

        main_page = MainPage(driver)
        main_page.add_bun_to_burger()
        main_page.add_ingredient_to_burger()
        main_page.click_place_order()

        order_modal = OrderModal(driver)
        order_modal.wait_for_modal_open()
        order_modal.close_by_cross()

        order_feed_page.open(base_url)
        order_feed_page.refresh()
        new_total = order_feed_page.get_total_orders_count()

        assert new_total > initial_total

    @allure.title("При создании заказа счетчик 'Выполнено за сегодня' увеличивается")
    def test_today_orders_counter_increases(self, driver, base_url, test_user):
        # Проверяет увеличение счетчика 'Выполнено за сегодня'

        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open(base_url)
        initial_today = order_feed_page.get_today_orders_count()

        login_page = LoginPage(driver)
        login_page.open(base_url)
        login_page.login(test_user["email"], test_user["password"])

        main_page = MainPage(driver)
        main_page.add_bun_to_burger()
        main_page.add_ingredient_to_burger()
        main_page.click_place_order()

        order_modal = OrderModal(driver)
        order_modal.wait_for_modal_open()
        order_modal.close_by_cross()

        order_feed_page.open(base_url)
        order_feed_page.refresh()
        new_today = order_feed_page.get_today_orders_count()

        assert new_today > initial_today

    @allure.title("После оформления заказа его номер появляется в разделе 'В работе'")
    def test_order_appears_in_progress(self, driver, base_url, test_user):
        # Проверяет, что номер заказа появляется в разделе 'В работе'
        
        login_page = LoginPage(driver)
        login_page.open(base_url)
        login_page.login(test_user["email"], test_user["password"])

        main_page = MainPage(driver)
        main_page.add_bun_to_burger()
        main_page.add_ingredient_to_burger()
        main_page.click_place_order()

        order_modal = OrderModal(driver)
        order_modal.wait_for_modal_open()
        order_number = str(order_modal.get_order_number())
        order_modal.close_by_cross()

        main_page.click_order_feed()
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.wait_for_order_in_progress()

        orders_in_progress = order_feed_page.get_orders_in_progress()
        found = any(order_number in order for order in orders_in_progress)

        assert found