# pages/locators.py

from selenium.webdriver.common.by import By


class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@name='name']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")
    ACCOUNT_LINK = (By.XPATH, "//a[contains(@href, '/account')]")
    # Альтернативный локатор для Firefox
    ACCOUNT_LINK_ALT = (By.CSS_SELECTOR, "a[href='/account']")


class RegisterPageLocators:
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")


class ForgotPasswordPageLocators:
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    RECOVER_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    SHOW_PASSWORD_BUTTON = (By.CLASS_NAME, "input__icon-action")
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")


class AccountPageLocators:
    PROFILE_LINK = (By.XPATH, "//a[text()='Профиль']")
    ORDER_HISTORY_LINK = (By.XPATH, "//a[text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    # Альтернативные локаторы для Firefox
    LOGOUT_BUTTON_ALT = (By.CSS_SELECTOR, "button.Account_button__14Yp3")


class HistoryPageLocators:
    ORDER_LIST = (By.CLASS_NAME, "OrderHistory_listItem__2x95r")
    FIRST_ORDER = (By.XPATH, "//li[contains(@class,'OrderHistory_listItem__2x95r')][1]")


class ConstructorPageLocators:
    BUN_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab__') and text()='Булки']")
    SAUCE_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab__') and text()='Соусы']")
    FILLINGS_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab__') and text()='Начинки']")

    INGREDIENT_ITEM = (By.CLASS_NAME, "BurgerIngredient_ingredient__1TVf6")
    BUN_ITEM = (By.XPATH, "//img[@alt='Краторная булка N-200i']/parent::a")
    BUN_ITEM_ALT = (By.XPATH, "//a[contains(@href, 'bun-02')]")
    SAUCE_ITEM = (By.XPATH, "//img[@alt='Соус с шипами Антарианского плоскоходца']/parent::a")

    INGREDIENT_COUNTER = (By.CLASS_NAME, "counter_counter__num__3nue1")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal__P3_V5')]//h2[contains(@class, 'text_type_digits-large')]")
    CLOSE_MODAL_BUTTON = (By.CLASS_NAME, "Modal_modal__close__TnseK")
    MODAL_TITLE = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title__2L34m') and contains(text(), 'Детали ингредиента')]")
    FEED_LINK = (By.XPATH, "//a[contains(@href, '/feed')]")


class FeedPageLocators:
    ORDER_LIST = (By.CLASS_NAME, "OrderHistory_listItem__2x95r")
    FIRST_ORDER = (By.XPATH, "//li[contains(@class,'OrderHistory_listItem__2x95r')][1]")
    ORDER_MODAL = (By.CLASS_NAME, "Modal_modal__container__Wo2l_")
    ORDER_NUMBER_IN_FEED = (By.XPATH, "//li[contains(@class, 'OrderHistory_listItem__2x95r')]//p[contains(@class, 'text_type_digits-default')]")
    COMPLETED_TOTAL = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p[1]")
    COMPLETED_TODAY = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p[1]")
    ORDERS_IN_WORK = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady__')]//li")