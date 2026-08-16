# Page Object для страницы личного кабинета.

import allure
from pages.base_page import BasePage
from locators.profile_page_locators import ProfilePageLocators

class ProfilePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Кликнуть 'История заказов'")
    def go_to_order_history(self):
        # Переход в раздел истории заказов

        self._click(ProfilePageLocators.ORDER_HISTORY_LINK)

    @allure.step("Кликнуть 'Выход'")
    def click_logout(self):
        # Выход из аккаунта

        self._click(ProfilePageLocators.LOGOUT_BUTTON)

    @allure.step("Проверить, что открыт профиль")
    def is_profile_page_open(self):
        # Проверка, что мы в профиле

        return self._is_visible(ProfilePageLocators.PROFILE_HEADER)

    @allure.step("Проверить, что открыта история заказов")
    def is_order_history_open(self):
        # Проверка, что мы в истории заказов

        return self._is_visible(ProfilePageLocators.ORDER_HISTORY_LIST)

    @allure.step("Получить номера заказов из истории")
    def get_order_numbers(self):
        # Получение списка номеров заказов из истории
        
        import re
        elements = self._find_elements(ProfilePageLocators.ORDER_NUMBER_IN_HISTORY)
        numbers = []
        for el in elements:
            text = el.text
            nums = re.findall(r'\d+', text)
            if nums:
                numbers.append(nums[0])
        return numbers