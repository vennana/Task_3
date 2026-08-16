# Локаторы для страницы личного кабинета.

from selenium.webdriver.common.by import By


class ProfilePageLocators:
    PROFILE_HEADER = (By.XPATH, "//h2[text()='Профиль']")
    ORDER_HISTORY_LINK = (By.XPATH, "//a[text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    ORDER_HISTORY_LIST = (By.XPATH, "//div[contains(@class, 'OrderHistory_list')]")
    ORDER_NUMBER_IN_HISTORY = (By.XPATH, "//div[contains(@class, 'OrderHistory_order')]//p[contains(@class, 'text_type_digits-default')]")