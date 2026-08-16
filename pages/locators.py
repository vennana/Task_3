from selenium.webdriver.common.by import By

class LoginPageLocators:
    EMAIL_INPUT = (By.NAME, "name")  # Уточнить селектор
    PASSWORD_INPUT = (By.NAME, "Пароль")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")

class RegisterPageLocators:
    NAME_INPUT = (By.NAME, "name")  # Может быть name="name"
    EMAIL_INPUT = (By.NAME, "name") # Проверить, что у поля email name="name"
    PASSWORD_INPUT = (By.NAME, "Пароль")
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")

class ForgotPasswordPageLocators:
    EMAIL_INPUT = (By.NAME, "name")  # Проверить
    RECOVER_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    SHOW_PASSWORD_BUTTON = (By.CLASS_NAME, "input__icon-action")  # Иконка глаза
    PASSWORD_INPUT = (By.NAME, "Пароль")  # На странице восстановления пароль может быть активным

class AccountPageLocators:
    PROFILE_LINK = (By.XPATH, "//a[text()='Профиль']")
    ORDER_HISTORY_LINK = (By.XPATH, "//a[text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")

class HistoryPageLocators:
    ORDER_LIST = (By.CLASS_NAME, "OrderHistory_listItem__2x95r")  # Уточнить
    FIRST_ORDER = (By.XPATH, "//li[contains(@class,'OrderHistory_listItem__2x95r')][1]")

class ConstructorPageLocators:
    BUN_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab__') and text()='Булки']")
    SAUCE_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab__') and text()='Соусы']")
    FILLINGS_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab__') and text()='Начинки']")
    INGREDIENT_ITEM = (By.CLASS_NAME, "BurgerIngredient_ingredient__1TVf6")  # Первый ингредиент
    BUN_ITEM = (By.XPATH, "//a[contains(@href, 'bun-02')]")  # Пример для булки
    SAUCE_ITEM = (By.XPATH, "//a[contains(@href, 'sauce-01')]")
    FILLING_ITEM = (By.XPATH, "//a[contains(@href, 'sp_1')]")
    INGREDIENT_COUNTER = (By.CLASS_NAME, "counter_counter__num__3nue1")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal__P3_V5')]//h2[contains(@class, 'text_type_digits-large')]")
    CLOSE_MODAL_BUTTON = (By.CLASS_NAME, "Modal_modal__close__TnseK")
    ADD_INGREDIENT_BUTTON = (By.XPATH, "//button[text()='Добавить']") # В модалке ингредиента

class FeedPageLocators:
    ORDER_LIST = (By.CLASS_NAME, "OrderHistory_listItem__2x95r")  # Уточнить
    FIRST_ORDER = (By.XPATH, "//li[contains(@class,'OrderHistory_listItem__2x95r')][1]")
    ORDER_MODAL = (By.CLASS_NAME, "Modal_modal__container__Wo2l_")
    ORDER_NUMBER_IN_FEED = (By.XPATH, "//li[contains(@class, 'OrderHistory_listItem__2x95r')]//p[contains(@class, 'text_type_digits-default')]")
    COMPLETED_TOTAL = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p[1]")
    COMPLETED_TODAY = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p[1]")
    ORDERS_IN_WORK = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady__')]//li")  # Список заказов в работе