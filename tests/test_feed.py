# tests/test_feed.py

import pytest
import allure
import time
from pages.locators import ConstructorPageLocators, FeedPageLocators


@allure.feature("Лента заказов")
class TestFeed:

    @allure.story("Просмотр заказов")
    @allure.title("Клик на заказ открывает модальное окно с деталями")
    def test_order_modal_opens_from_feed(self, driver, feed_page):
        feed_page.open()
        
        # Ждем появления заказов
        try:
            feed_page.wait_for_element_visible(FeedPageLocators.FIRST_ORDER, timeout=20)
        except:
            pytest.skip("Нет заказов в ленте")
            
        feed_page.click_element(FeedPageLocators.FIRST_ORDER)
        modal = feed_page.wait_for_element_visible(FeedPageLocators.ORDER_MODAL, timeout=10)
        assert modal is not None, "Модальное окно заказа не открылось"

    @allure.story("История заказов")
    @allure.title("Заказы пользователя отображаются на странице Лента заказов")
    def test_user_orders_appear_in_feed(self, driver, constructor_page, login_page, feed_page, api_client):
        email, password, name, access_token = api_client.create_test_user()
        assert email is not None, "Не удалось создать пользователя через API"

        login_page.open()
        login_page.login(email, password)
        assert login_page.wait_for_url_to_contain("/"), "Не удалось авторизоваться"

        constructor_page.open()
        constructor_page.add_bun_to_order()
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.SAUCE_ITEM)
        constructor_page.place_order()

        # Ждем появления номера заказа
        constructor_page.wait_for_element_visible(ConstructorPageLocators.ORDER_NUMBER_MODAL, timeout=20)
        order_number = constructor_page.get_order_number()
        assert order_number != "", "Номер заказа не получен"
        constructor_page.close_order_modal()

        # Переходим в ленту заказов
        feed_page.open()
        feed_page.wait_for_url_to_contain("/feed")
        
        # Ждем появления заказов в ленте
        time.sleep(3)
        feed_page.wait_for_element_visible(FeedPageLocators.ORDER_NUMBER_IN_FEED, timeout=20)

        order_numbers = feed_page.find_elements(FeedPageLocators.ORDER_NUMBER_IN_FEED)
        numbers_text = [el.text for el in order_numbers]

        # Проверяем наличие номера заказа
        found = any(order_number in num for num in numbers_text)
        assert found, f"Заказ {order_number} не найден в ленте"

        if access_token:
            api_client.delete_user(access_token)

    @allure.story("Счетчики заказов")
    @allure.title("При создании нового заказа счётчик Выполнено за всё время увеличивается")
    def test_completed_total_increases(self, driver, constructor_page, login_page, feed_page, api_client):
        email, password, name, access_token = api_client.create_test_user()
        assert email is not None, "Не удалось создать пользователя через API"

        login_page.open()
        login_page.login(email, password)
        assert login_page.wait_for_url_to_contain("/"), "Не удалось авторизоваться"

        feed_page.open()
        feed_page.wait_for_url_to_contain("/feed")
        time.sleep(2)
        feed_page.wait_for_element_visible(FeedPageLocators.COMPLETED_TOTAL, timeout=15)

        total_before = feed_page.get_text(FeedPageLocators.COMPLETED_TOTAL)
        total_before = int(total_before) if total_before.isdigit() else 0

        constructor_page.open()
        constructor_page.add_bun_to_order()
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.SAUCE_ITEM)
        constructor_page.place_order()

        constructor_page.wait_for_element_visible(ConstructorPageLocators.ORDER_NUMBER_MODAL, timeout=20)
        constructor_page.close_order_modal()

        feed_page.open()
        feed_page.wait_for_url_to_contain("/feed")
        time.sleep(3)
        feed_page.wait_for_element_visible(FeedPageLocators.COMPLETED_TOTAL, timeout=15)

        total_after = feed_page.get_text(FeedPageLocators.COMPLETED_TOTAL)
        total_after = int(total_after) if total_after.isdigit() else 0

        assert total_after > total_before, \
            f"Счетчик за все время не увеличился: {total_before} -> {total_after}"

        if access_token:
            api_client.delete_user(access_token)

    @allure.story("Счетчики заказов")
    @allure.title("При создании нового заказа счётчик Выполнено за сегодня увеличивается")
    def test_completed_today_increases(self, driver, constructor_page, login_page, feed_page, api_client):
        email, password, name, access_token = api_client.create_test_user()
        assert email is not None, "Не удалось создать пользователя через API"

        login_page.open()
        login_page.login(email, password)
        assert login_page.wait_for_url_to_contain("/"), "Не удалось авторизоваться"

        feed_page.open()
        feed_page.wait_for_url_to_contain("/feed")
        time.sleep(2)
        feed_page.wait_for_element_visible(FeedPageLocators.COMPLETED_TODAY, timeout=15)

        today_before = feed_page.get_text(FeedPageLocators.COMPLETED_TODAY)
        today_before = int(today_before) if today_before.isdigit() else 0

        constructor_page.open()
        constructor_page.add_bun_to_order()
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.SAUCE_ITEM)
        constructor_page.place_order()

        constructor_page.wait_for_element_visible(ConstructorPageLocators.ORDER_NUMBER_MODAL, timeout=20)
        constructor_page.close_order_modal()

        feed_page.open()
        feed_page.wait_for_url_to_contain("/feed")
        time.sleep(3)
        feed_page.wait_for_element_visible(FeedPageLocators.COMPLETED_TODAY, timeout=15)

        today_after = feed_page.get_text(FeedPageLocators.COMPLETED_TODAY)
        today_after = int(today_after) if today_after.isdigit() else 0

        assert today_after > today_before, \
            f"Счетчик за сегодня не увеличился: {today_before} -> {today_after}"

        if access_token:
            api_client.delete_user(access_token)

    @allure.story("Раздел В работе")
    @allure.title("После оформления заказа его номер появляется в разделе В работе")
    def test_order_number_appears_in_work_section(self, driver, constructor_page, login_page, feed_page, api_client):
        email, password, name, access_token = api_client.create_test_user()
        assert email is not None, "Не удалось создать пользователя через API"

        login_page.open()
        login_page.login(email, password)
        assert login_page.wait_for_url_to_contain("/"), "Не удалось авторизоваться"

        constructor_page.open()
        constructor_page.add_bun_to_order()
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.SAUCE_ITEM)
        constructor_page.place_order()

        constructor_page.wait_for_element_visible(ConstructorPageLocators.ORDER_NUMBER_MODAL, timeout=20)
        order_number = constructor_page.get_order_number()
        assert order_number != "", "Номер заказа не получен"
        constructor_page.close_order_modal()

        feed_page.open()
        feed_page.wait_for_url_to_contain("/feed")
        time.sleep(3)
        feed_page.wait_for_element_visible(FeedPageLocators.ORDERS_IN_WORK, timeout=20)

        orders_in_work = feed_page.find_elements(FeedPageLocators.ORDERS_IN_WORK)
        order_numbers_in_work = [el.text for el in orders_in_work]

        assert order_number in order_numbers_in_work, \
            f"Заказ {order_number} не найден в разделе 'В работе'"

        if access_token:
            api_client.delete_user(access_token)