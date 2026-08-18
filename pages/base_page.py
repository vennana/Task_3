# pages/base_page.py

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException, ElementClickInterceptedException
import time


class BasePage:
    DEFAULT_TIMEOUT = 20

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.DEFAULT_TIMEOUT)

    def open_page(self, url):
        self.driver.get(url)

    def find_element(self, locator, timeout=None):
        if timeout is None:
            timeout = self.DEFAULT_TIMEOUT
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
        except TimeoutException:
            return None

    def find_elements(self, locator, timeout=None):
        if timeout is None:
            timeout = self.DEFAULT_TIMEOUT
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_all_elements_located(locator)
            )
        except TimeoutException:
            return []

    def click_element(self, locator, timeout=None):
        if timeout is None:
            timeout = self.DEFAULT_TIMEOUT
        
        # Пробуем обычный клик
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            time.sleep(0.5)
            element.click()
            return True
        except (ElementClickInterceptedException, StaleElementReferenceException):
            # Пробуем JavaScript клик
            try:
                element = self.find_element(locator, timeout)
                self.driver.execute_script("arguments[0].click();", element)
                return True
            except Exception:
                return False

    def send_keys_to_element(self, locator, text, timeout=None):
        if timeout is None:
            timeout = self.DEFAULT_TIMEOUT
        try:
            element = self.find_element(locator, timeout)
            if element:
                self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
                time.sleep(0.3)
                element.clear()
                element.send_keys(text)
                return True
        except Exception:
            return False
        return False

    def get_text(self, locator, timeout=None):
        if timeout is None:
            timeout = self.DEFAULT_TIMEOUT
        element = self.find_element(locator, timeout)
        return element.text if element else ""

    def is_element_present(self, locator, timeout=2):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def wait_for_url_to_contain(self, partial_url, timeout=None):
        if timeout is None:
            timeout = self.DEFAULT_TIMEOUT
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.url_contains(partial_url)
            )
            return True
        except TimeoutException:
            return False

    def wait_for_element_visible(self, locator, timeout=None):
        if timeout is None:
            timeout = self.DEFAULT_TIMEOUT
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
        except TimeoutException:
            return None

    def wait_for_element_clickable(self, locator, timeout=None):
        if timeout is None:
            timeout = self.DEFAULT_TIMEOUT
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
        except TimeoutException:
            return None

    def wait_for_element_invisible(self, locator, timeout=None):
        if timeout is None:
            timeout = self.DEFAULT_TIMEOUT
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def wait_for_text_in_element(self, locator, text, timeout=None):
        if timeout is None:
            timeout = self.DEFAULT_TIMEOUT
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.text_to_be_present_in_element(locator, text)
            )
            return True
        except TimeoutException:
            return False