from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
        except TimeoutException:
            return None

    def find_elements(self, locator, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_all_elements_located(locator)
            )
        except TimeoutException:
            return []

    def click_element(self, locator, timeout=10):
        element = self.find_element(locator, timeout)
        if element:
            try:
                element.click()
                return True
            except Exception:
                self.driver.execute_script("arguments[0].click();", element)
                return True
        return False

    def send_keys_to_element(self, locator, text, timeout=10):
        element = self.find_element(locator, timeout)
        if element:
            element.clear()
            element.send_keys(text)
            return True
        return False

    def get_text(self, locator, timeout=10):
        element = self.find_element(locator, timeout)
        return element.text if element else ""

    def is_element_present(self, locator, timeout=1):
        return self.find_element(locator, timeout) is not None

    def wait_for_url_to_contain(self, partial_url, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.url_contains(partial_url)
            )
            return True
        except TimeoutException:
            return False

    def wait_for_element_visible(self, locator, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
        except TimeoutException:
            return None

    def wait_for_element_clickable(self, locator, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
        except TimeoutException:
            return None