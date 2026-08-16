import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from api_client import APIClient
from config import BASE_URL

# Фикстуры для драйверов
@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser_name = request.param
    if browser_name == "chrome":
        options = ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        # options.add_argument("--headless")  # Для CI можно раскомментировать
        driver = webdriver.Chrome(options=options)
    elif browser_name == "firefox":
        options = FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        # options.add_argument("--headless")  # Для CI можно раскомментировать
        driver = webdriver.Firefox(options=options)
    else:
        raise ValueError("Unsupported browser")
    yield driver
    driver.quit()

# Фикстура для API-клиента
@pytest.fixture
def api_client():
    return APIClient()

# Фикстура для создания и удаления тестового пользователя
@pytest.fixture
def test_user(api_client):
    email, password, name, access_token = api_client.create_test_user()
    if not email:
        pytest.fail("Failed to create test user via API")
    yield email, password, name
    if access_token:
        api_client.delete_user(access_token)

# Фикстура для получения токена авторизации
@pytest.fixture
def auth_token(api_client, test_user):
    email, password, name = test_user
    response = api_client.login_user(email, password)
    if response.status_code == 200:
        token = response.json().get("accessToken")
        return token
    else:
        return None

# Фикстуры для страниц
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
