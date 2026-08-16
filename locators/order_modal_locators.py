# Локаторы для модального окна заказа и ингредиента.

from selenium.webdriver.common.by import By

class OrderModalLocators:
    MODAL_WINDOW = (By.XPATH, "//section[contains(@class, 'Modal_modal')]")
    CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    ORDER_NUMBER = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title')]")
    INGREDIENT_NAME = (By.XPATH, "//h2[text()='Детали ингредиента']/following-sibling::h3")
    ORDER_ID_LABEL = (By.XPATH, "//p[text()='идентификатор заказа']")
    ORDER_STATUS = (By.XPATH, "//p[text()='Ваш заказ начали готовить']")
    ORDER_READY_ANIMATION = (By.XPATH, "//img[contains(@alt, 'tick')]")