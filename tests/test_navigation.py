import allure


@allure.feature("Навигация")
class TestNavigation:

    @allure.story("Личный кабинет")
    @allure.title("Переход по клику на Личный кабинет")
    def test_open_account(self, constructor_page, login_page, test_user):
        login_page.open()
        login_page.login(test_user["email"], test_user["password"])
        constructor_page.open_account()
        # Проверяем, что URL содержит /account
        assert constructor_page.wait_for_url_contains("account"), \
            "Не произошел переход в личный кабинет"

    @allure.story("Личный кабинет")
    @allure.title("Переход в раздел История заказов")
    def test_open_order_history(self, account_page, login_page, test_user):
        login_page.open()
        login_page.login(test_user["email"], test_user["password"])
        account_page.open()
        account_page.open_order_history()
        # Проверяем, что URL содержит /order-history
        assert account_page.wait_for_url_contains("order-history"), \
            "Не произошел переход в историю заказов"

    @allure.story("Личный кабинет")
    @allure.title("Выход из аккаунта")
    def test_logout(self, account_page, login_page, test_user):
        login_page.open()
        login_page.login(test_user["email"], test_user["password"])
        account_page.open()
        account_page.logout()
        # Проверяем, что URL содержит /login
        assert account_page.wait_for_url_contains("login"), \
            "Не произошел выход из аккаунта"

    @allure.story("Конструктор")
    @allure.title("Переход по клику на Конструктор")
    def test_open_constructor(self, account_page, login_page, test_user):
        login_page.open()
        login_page.login(test_user["email"], test_user["password"])
        account_page.open()
        account_page.open_constructor()
        # Проверяем, что URL содержит главную страницу
        assert account_page.wait_for_url("/"), \
            "Не произошел переход на страницу конструктора"

    @allure.story("Лента заказов")
    @allure.title("Переход по клику на Лента заказов")
    def test_open_feed(self, constructor_page):
        constructor_page.open()
        constructor_page.open_feed()
        # Проверяем, что URL содержит /feed
        assert constructor_page.wait_for_url_contains("feed"), \
            "Не произошел переход в ленту заказов"