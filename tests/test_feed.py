import pytest
import allure
from pages.locators import ConstructorPageLocators, FeedPageLocators

@allure.feature("Лента заказов")
class TestFeed:

    @allure.story("Просмотр заказов")
    @allure.title("Клик на заказ открывает модальное окно с деталями")
    def test_order_modal_opens_from_feed(self, driver, feed_page):
        feed_page.open()
        
        # Проверяем, что есть хотя бы один заказ
        orders = feed_page.find_elements(FeedPageLocators.ORDER_LIST)
        if not orders:
            pytest.skip("No orders available in feed")
        
        # Кликаем на первый заказ
        feed_page.click_on_first_order()
        
        # Проверяем, что модальное окно открылось
        assert feed_page.is_order_modal_open()

    @allure.story("История заказов")
    @allure.title("Заказы пользователя отображаются на странице Лента заказов")
    def test_user_orders_appear_in_feed(self, driver, constructor_page, login_page, test_user, feed_page):
        email, password, _ = test_user
        login_page.open()
        login_page.login(email, password)
        login_page.wait_for_url_to_contain("/")
        
        # Создаем заказ
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.BUN_ITEM)
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.SAUCE_ITEM)
        constructor_page.place_order()
        
        # Получаем номер созданного заказа
        order_number = constructor_page.get_order_number()
        constructor_page.close_order_modal()
        
        # Переходим в ленту заказов
        feed_page.open()
        
        # Ищем наш заказ в ленте
        order_numbers = feed_page.get_order_numbers_from_feed()
        
        # Проверяем, что номер нашего заказа есть в ленте
        assert any(order_number in num for num in order_numbers)

    @allure.story("Счетчики заказов")
    @allure.title("При создании нового заказа счётчик Выполнено за всё время увеличивается")
    def test_completed_total_increases(self, driver, constructor_page, login_page, test_user, feed_page):
        email, password, _ = test_user
        login_page.open()
        login_page.login(email, password)
        login_page.wait_for_url_to_contain("/")
        
        # Запоминаем текущее значение счетчика
        feed_page.open()
        total_before = int(feed_page.get_completed_total())
        
        # Создаем заказ
        constructor_page.open()
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.BUN_ITEM)
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.SAUCE_ITEM)
        constructor_page.place_order()
        constructor_page.close_order_modal()
        
        # Проверяем значение счетчика после создания заказа
        feed_page.open()
        total_after = int(feed_page.get_completed_total())
        
        assert total_after > total_before

    @allure.story("Счетчики заказов")
    @allure.title("При создании нового заказа счётчик Выполнено за сегодня увеличивается")
    def test_completed_today_increases(self, driver, constructor_page, login_page, test_user, feed_page):
        email, password, _ = test_user
        login_page.open()
        login_page.login(email, password)
        login_page.wait_for_url_to_contain("/")
        
        # Запоминаем текущее значение счетчика
        feed_page.open()
        today_before = int(feed_page.get_completed_today())
        
        # Создаем заказ
        constructor_page.open()
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.BUN_ITEM)
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.SAUCE_ITEM)
        constructor_page.place_order()
        constructor_page.close_order_modal()
        
        # Проверяем значение счетчика после создания заказа
        feed_page.open()
        today_after = int(feed_page.get_completed_today())
        
        assert today_after > today_before

    @allure.story("Раздел В работе")
    @allure.title("После оформления заказа его номер появляется в разделе В работе")
    def test_order_number_appears_in_work_section(self, driver, constructor_page, login_page, test_user, feed_page):
        email, password, _ = test_user
        login_page.open()
        login_page.login(email, password)
        login_page.wait_for_url_to_contain("/")
        
        # Создаем заказ
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.BUN_ITEM)
        constructor_page.add_ingredient_to_order(ConstructorPageLocators.SAUCE_ITEM)
        constructor_page.place_order()
        
        # Получаем номер заказа
        order_number = constructor_page.get_order_number()
        constructor_page.close_order_modal()
        
        # Переходим в ленту заказов и проверяем раздел "В работе"
        feed_page.open()
        
        # Ждем появления заказа в разделе "В работе"
        import time
        time.sleep(2)  # Небольшая задержка для обновления данных
        
        orders_in_work = feed_page.get_orders_in_work()
        order_numbers_in_work = [el.text for el in orders_in_work]
        
        assert order_number in order_numbers_in_work