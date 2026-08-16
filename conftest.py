# Файл с фикстурами

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from config import BASE_URL, TEST_USER_EMAIL, TEST_USER_PASSWORD


def pytest_addoption(parser):
    # Добавляем кастомные опции для запуска тестов
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser: chrome or firefox"
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode"
    )


@pytest.fixture(scope="function")
def driver(request):
    # Фикстура для создания драйвера. Поддерживает Chrome и Firefox.

    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")

    if browser.lower() == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
    else:
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

    driver.maximize_window()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


@pytest.fixture
def base_url():
    # Фикстура с базовым URL

    return BASE_URL


@pytest.fixture
def test_user():
    # Фикстура с тестовыми данными пользователя
    
    return {
        "email": TEST_USER_EMAIL,
        "password": TEST_USER_PASSWORD
    }