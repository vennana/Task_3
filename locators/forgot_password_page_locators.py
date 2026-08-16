# Локаторы для страницы восстановления пароля.

from selenium.webdriver.common.by import By

class ForgotPasswordPageLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@name='name']")
    NEW_PASSWORD_INPUT = (By.XPATH, "//input[@name='Введите новый пароль']")
    RESTORE_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    PASSWORD_TOGGLE_ICON = (By.XPATH, "//div[contains(@class, 'input__icon-action')]")
    HEADER_TEXT = (By.XPATH, "//h2[text()='Восстановление пароля']")
    PASSWORD_FIELD_ACTIVE = (By.XPATH, "//input[@name='Введите новый пароль' and contains(@class, 'input__textfield_active')]")