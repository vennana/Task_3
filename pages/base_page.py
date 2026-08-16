# Базовый класс для всех Page Object. 

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import allure


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открыть URL: {url}")
    def open_url(self, url):
       # Открывает указанный URL

        self.driver.get(url)
        return self

    def _wait_for_element(self, locator, timeout=10):
        # Ожидает появления элемента на странице

        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def _wait_for_clickable(self, locator, timeout=10):
        # Ожидает, когда элемент станет кликабельным

        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def _click(self, locator):
        # Кликает по элементу

        element = self._wait_for_clickable(locator)
        element.click()

    def _input_text(self, locator, text):
        # Вводит текст в поле ввода

        element = self._wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    def _get_text(self, locator):
        # Получает текст элемента

        return self._wait_for_element(locator).text

    def _is_visible(self, locator, timeout=10):
        # Проверяет, виден ли элемент на странице

        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def _is_present(self, locator, timeout=5):
        # Проверяет, присутствует ли элемент в DOM

        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def _wait_until_invisible(self, locator, timeout=10):
        # Ожидает, пока элемент станет невидимым

        WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    def _get_current_url(self):
        # Получает текущий URL

        return self.driver.current_url

    def _drag_and_drop(self, source_locator, target_locator):
        # Перетаскивает элемент из источника в цель

        from selenium.webdriver.common.action_chains import ActionChains
        source = self._wait_for_element(source_locator)
        target = self._wait_for_element(target_locator)
        ActionChains(self.driver).drag_and_drop(source, target).perform()

    def _find_elements(self, locator):
        # Находит все элементы по локатору

        return self.driver.find_elements(*locator)

    def _refresh(self):
        # Обновляет страницу
        
        self.driver.refresh()