import random

import pytest

from api_client import APIClient
from browser_factory import BrowserFactory
from pages.account_page import AccountPage
from pages.constructor_page import ConstructorPage
from pages.feed_page import FeedPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.history_page import HistoryPage
from pages.login_page import LoginPage
from pages.register_page import RegisterPage


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="all",
        choices=["all", "chrome", "firefox"],
        help="Браузер: chrome, firefox или all",
    )


def pytest_generate_tests(metafunc):
    if "browser_name" in metafunc.fixturenames:
        selected = metafunc.config.getoption("--browser")
        browsers = ["chrome", "firefox"] if selected == "all" else [selected]
        metafunc.parametrize("browser_name", browsers, scope="function")


@pytest.fixture
def driver(browser_name):
    browser = BrowserFactory.create(browser_name)
    yield browser
    browser.quit()


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def test_user(api_client):
    """Создает тестового пользователя через API"""
    user = api_client.create_test_user()
    yield user
    if user and user.get("access_token"):
        api_client.delete_user(user["access_token"])


@pytest.fixture
def registration_data(api_client):
    data = {
        "name": "Test User",
        "email": f"registration_{random.randint(100000, 99999999)}@example.com",
        "password": "Password123!",
    }
    yield data

    try:
        response = api_client.login_user(data["email"], data["password"])
        if response.ok:
            api_client.delete_user(response.json()["accessToken"])
    except:
        pass


@pytest.fixture
def login_page(driver):
    return LoginPage(driver)


@pytest.fixture
def register_page(driver):
    return RegisterPage(driver)


@pytest.fixture
def forgot_password_page(driver):
    return ForgotPasswordPage(driver)


@pytest.fixture
def account_page(driver):
    return AccountPage(driver)


@pytest.fixture
def history_page(driver):
    return HistoryPage(driver)


@pytest.fixture
def constructor_page(driver):
    return ConstructorPage(driver)


@pytest.fixture
def feed_page(driver):
    return FeedPage(driver)