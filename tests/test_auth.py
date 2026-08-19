import allure


@allure.feature("Авторизация и регистрация")
class TestAuth:

    @allure.story("Восстановление пароля")
    @allure.title("Переход на страницу восстановления пароля по кнопке")
    def test_forgot_password_link(self, login_page):
        login_page.open()
        login_page.open_forgot_password()
        assert login_page.wait_for_url_contains("forgot-password"), \
            "Страница восстановления пароля не открылась"

    @allure.story("Восстановление пароля")
    @allure.title("Ввод почты и переход к восстановлению пароля")
    def test_recover_password(self, forgot_password_page):
        forgot_password_page.open()
        forgot_password_page.recover_password("test@example.com")
        assert forgot_password_page.wait_for_url_contains("reset-password"), \
            "Не произошел переход на страницу сброса пароля"

    @allure.story("Восстановление пароля")
    @allure.title("Кнопка показать/скрыть пароль делает поле активным")
    def test_show_password(self, forgot_password_page):
        forgot_password_page.open()
        forgot_password_page.recover_password("test@example.com")
        forgot_password_page.enter_password("Password123!")
        forgot_password_page.show_password()
        assert forgot_password_page.password_type_is_text(), \
            "Поле пароля не стало активным после нажатия на кнопку показать пароль"

    @allure.story("Регистрация")
    @allure.title("Успешная регистрация нового пользователя")
    def test_registration(self, register_page, registration_data):
        register_page.open()
        register_page.register(
            registration_data["name"],
            registration_data["email"],
            registration_data["password"],
        )
        assert register_page.wait_for_url_contains("login"), \
            "Не произошел переход на страницу входа после регистрации"

    @allure.story("Авторизация")
    @allure.title("Успешная авторизация зарегистрированного пользователя")
    def test_login(self, login_page, test_user):
        login_page.open()
        login_page.login(test_user["email"], test_user["password"])
        assert login_page.is_logged_in(), \
            "Не удалось авторизоваться: ссылка на аккаунт не отображается"