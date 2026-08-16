# Локаторы для страницы ленты заказов.

from selenium.webdriver.common.by import By

class OrderFeedPageLocators:
    ORDER_FEED_HEADER = (By.XPATH, "//h1[text()='Лента заказов']")
    ORDER_CARD = (By.XPATH, "//a[contains(@class, 'OrderFeed_orderLink')]")
    TOTAL_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за всё время']/following-sibling::p[contains(@class, 'text_type_digits')]")
    TODAY_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня']/following-sibling::p[contains(@class, 'text_type_digits')]")
    IN_PROGRESS_ORDER = (By.XPATH, "//div[contains(@class, 'OrderFeed_ordersReady')]//li")
    ORDERS_IN_PROGRESS_SECTION = (By.XPATH, "//div[contains(@class, 'OrderFeed_ordersReady')]")