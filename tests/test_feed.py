import allure


@allure.feature("Лента заказов")
class TestFeed:

    @allure.story("Просмотр заказов")
    @allure.title("Клик на заказ открывает модальное окно с деталями")
    def test_order_modal_opens(self, feed_page):
        feed_page.open()
        # Ждем появления заказов в ленте
        feed_page.wait_for_element_visible(feed_page.locators.ORDERS)
        feed_page.open_first_order()
        # Проверяем, что модальное окно заказа открылось
        assert feed_page.order_modal_is_visible(), \
            "Модальное окно с деталями заказа не открылось"

    @allure.story("Просмотр заказов")
    @allure.title("Заказы пользователя отображаются в Ленте заказов")
    def test_user_order_appears_in_feed(self, feed_page, api_client, test_user):
        order_number = api_client.create_order(test_user["access_token"])
        feed_page.open()
        # Проверяем, что номер заказа появился в ленте
        assert feed_page.order_number_is_in_feed(order_number), \
            f"Заказ {order_number} не отображается в ленте заказов"

    @allure.story("Счётчики заказов")
    @allure.title("Счётчик Выполнено за всё время увеличивается")
    def test_completed_total_increases(self, feed_page, api_client, test_user):
        feed_page.open()
        before = feed_page.get_completed_total()
        api_client.create_order(test_user["access_token"])
        # Проверяем, что счетчик увеличился
        assert feed_page.completed_total_increased(before), \
            f"Счетчик 'Выполнено за всё время' не увеличился: было {before}"

    @allure.story("Счётчики заказов")
    @allure.title("Счётчик Выполнено за сегодня увеличивается")
    def test_completed_today_increases(self, feed_page, api_client, test_user):
        feed_page.open()
        before = feed_page.get_completed_today()
        api_client.create_order(test_user["access_token"])
        # Проверяем, что счетчик увеличился
        assert feed_page.completed_today_increased(before), \
            f"Счетчик 'Выполнено за сегодня' не увеличился: было {before}"

    @allure.story("Раздел В работе")
    @allure.title("После оформления заказа его номер появляется в разделе В работе")
    def test_order_appears_in_work(self, feed_page, constructor_page, login_page, test_user):
        login_page.open()
        login_page.login(test_user["email"], test_user["password"])
        constructor_page.open()
        constructor_page.add_bun()
        constructor_page.add_sauce()
        constructor_page.place_order()
        # Ждем появления номера заказа
        constructor_page.wait_for_element_visible(constructor_page.locators.ORDER_NUMBER_MODAL)
        order_number = constructor_page.get_order_number()
        constructor_page.close_order_modal()
        feed_page.open()
        # Проверяем, что заказ появился в разделе "В работе"
        assert feed_page.order_is_in_work(order_number), \
            f"Заказ {order_number} не появился в разделе 'В работе'"