from selenium.webdriver.common.by import By


class HeaderLocators:
    CONSTRUCTOR = (By.CSS_SELECTOR, "a[href='/']")
    FEED = (By.CSS_SELECTOR, "a[href='/feed']")
    ACCOUNT = (By.CSS_SELECTOR, "a[href='/account']")


class LoginPageLocators:
    EMAIL = (By.XPATH, "//input[@name='name']")
    PASSWORD = (By.XPATH, "//input[@name='Пароль']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")


class RegisterPageLocators:
    NAME = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    EMAIL = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")


class ForgotPasswordPageLocators:
    EMAIL = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    RECOVER_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    PASSWORD = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    SHOW_PASSWORD = (By.CLASS_NAME, "input__icon-action")


class AccountPageLocators:
    ORDER_HISTORY = (By.XPATH, "//a[text()='История заказов']")
    LOGOUT = (By.XPATH, "//button[text()='Выход']")


class HistoryPageLocators:
    ORDERS = (By.CLASS_NAME, "OrderHistory_listItem__2x95r")


class ConstructorPageLocators:
    INGREDIENTS = (By.CLASS_NAME, "BurgerIngredient_ingredient__1TVf6")
    BUN = (By.XPATH, "//a[.//img[@alt='Краторная булка N-200i']]")
    SAUCE = (By.XPATH, "//a[.//img[@alt='Соус с шипами Антарианского плоскоходца']]")
    INGREDIENT_COUNTER = (By.CLASS_NAME, "counter_counter__num__3nue1")
    CONSTRUCTOR = (By.CSS_SELECTOR, "section.BurgerConstructor_basket__29Cd7")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    INGREDIENT_MODAL_TITLE = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title__2L34m') and contains(text(), 'Детали ингредиента')]")
    ORDER_NUMBER_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal__P3_V5')]//h2[contains(@class, 'text_type_digits-large')]")
    CLOSE_MODAL = (By.CLASS_NAME, "Modal_modal__close__TnseK")
    CONSTRUCTOR_TOTAL = (By.CSS_SELECTOR, "section.BurgerConstructor_basket__29Cd7 p.text_type_digits-medium")


class FeedPageLocators:
    ORDERS = (By.CLASS_NAME, "OrderHistory_listItem__2x95r")
    ORDER_MODAL = (By.CLASS_NAME, "Modal_modal__container__Wo2l_")
    ORDER_NUMBERS = (By.XPATH, "//li[contains(@class, 'OrderHistory_listItem__2x95r')]//p[contains(@class, 'text_type_digits-default')]")
    COMPLETED_TOTAL = (By.XPATH, "//p[contains(text(), 'Выполнено за все время')]/following-sibling::p[1]")
    COMPLETED_TODAY = (By.XPATH, "//p[contains(text(), 'Выполнено за сегодня')]/following-sibling::p[1]")
    ORDERS_IN_WORK = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady__')]//li")