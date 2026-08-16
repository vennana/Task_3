# Локаторы для главной страницы (конструктор бургера).

from selenium.webdriver.common.by import By

class MainPageLocators:
    # Навигация по сайту

    CONSTRUCTOR_BUTTON = (By.XPATH, "//a[p[text()='Конструктор']]")
    ORDER_FEED_BUTTON = (By.XPATH, "//a[p[text()='Лента Заказов']]")
    PROFILE_BUTTON = (By.XPATH, "//a[p[text()='Личный Кабинет']]")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")

    # Ингредиенты для конструктора

    BUN_KRA_TOR = (By.XPATH, "//a[contains(@href, 'bun-02')]")
    BUN_FLUORESCENT = (By.XPATH, "//a[contains(@href, 'bun-01')]")
    SAUCE_SPICY = (By.XPATH, "//a[contains(@href, 'sauce-02')]")
    FILLING_MEAT = (By.XPATH, "//a[contains(@href, 'meat-03')]")

    # Конструктор

    CONSTRUCTOR_AREA = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]")
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

    # Каунтер ингредиента

    INGREDIENT_COUNTER = (By.XPATH, "//div[contains(@class, 'counter_counter')]//p")

    # Заголовок для проверки
    
    CONSTRUCTOR_HEADER = (By.XPATH, "//h1[text()='Соберите бургер']")