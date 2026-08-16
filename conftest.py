import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from api_client import APIClient


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to run tests: chrome or firefox"
    )


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser_name = request.param

    if hasattr(request.config, "getoption"):
        cmd_browser = request.config.getoption("--browser")
        if cmd_browser in ["chrome", "firefox"]:
            browser_name = cmd_browser

    if browser_name == "chrome":
        options = ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(options=options)
    elif browser_name == "firefox":
        options = FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        driver = webdriver.Firefox(options=options)
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    yield driver
    driver.quit()


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def login_page(driver):
    from pages.login_page import LoginPage
    return LoginPage(driver)


@pytest.fixture
def register_page(driver):
    from pages.register_page import RegisterPage
    return RegisterPage(driver)


@pytest.fixture
def forgot_password_page(driver):
    from pages.forgot_password_page import ForgotPasswordPage
    return ForgotPasswordPage(driver)


@pytest.fixture
def account_page(driver):
    from pages.account_page import AccountPage
    return AccountPage(driver)


@pytest.fixture
def history_page(driver):
    from pages.history_page import HistoryPage
    return HistoryPage(driver)


@pytest.fixture
def constructor_page(driver):
    from pages.constructor_page import ConstructorPage
    return ConstructorPage(driver)


@pytest.fixture
def feed_page(driver):
    from pages.feed_page import FeedPage
    return FeedPage(driver)