# Page Object для страницы ленты заказов.

import allure
from pages.base_page import BasePage
from locators.order_feed_page_locators import OrderFeedPageLocators

class OrderFeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Открыть ленту заказов")
    def open(self, base_url):
        # Открывает страницу ленты заказов

        self.open_url(f"{base_url}/feed")

    @allure.step("Кликнуть первый заказ в ленте")
    def click_first_order(self):
        # Клик по первому заказу в ленте

        orders = self._find_elements(OrderFeedPageLocators.ORDER_CARD)
        if orders:
            orders[0].click()

    @allure.step("Получить общее количество выполненных заказов")
    def get_total_orders_count(self):
        # Получение счетчика 'Выполнено за всё время'

        text = self._get_text(OrderFeedPageLocators.TOTAL_ORDERS_COUNTER)
        return int(text) if text.isdigit() else 0

    @allure.step("Получить количество заказов за сегодня")
    def get_today_orders_count(self):
        # Получение счетчика 'Выполнено за сегодня'

        text = self._get_text(OrderFeedPageLocators.TODAY_ORDERS_COUNTER)
        return int(text) if text.isdigit() else 0

    @allure.step("Получить номера заказов в работе")
    def get_orders_in_progress(self):
        # Получение номеров заказов в разделе 'В работе'

        elements = self._find_elements(OrderFeedPageLocators.IN_PROGRESS_ORDER)
        return [el.text.strip() for el in elements if el.text.strip()]

    @allure.step("Проверить, что открыта лента заказов")
    def is_order_feed_open(self):
        # Проверка, что мы на странице ленты заказов

        return self._is_visible(OrderFeedPageLocators.ORDER_FEED_HEADER)

    @allure.step("Проверить наличие заказа в ленте")
    def is_order_in_feed(self, order_number, timeout=10):
        # Проверка, что заказ с указанным номером есть в ленте

        from selenium.webdriver.common.by import By
        locator = (By.XPATH, f"//a[contains(@href, '{order_number}')]")
        return self._is_present(locator, timeout)

    @allure.step("Дождаться появления заказа в работе")
    def wait_for_order_in_progress(self):
        # Ожидание появления заказов в разделе 'В работе'

        self._wait_for_element(OrderFeedPageLocators.ORDERS_IN_PROGRESS_SECTION)

    @allure.step("Обновить страницу")
    def refresh(self):
        # Обновление страницы
        
        self._refresh()