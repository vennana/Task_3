import allure


@allure.feature("Заказы")
class TestOrder:

    @allure.story("Создание заказа")
    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_authorized_user_can_place_order(self, constructor_page, login_page, test_user):
        login_page.open()
        login_page.login(test_user["email"], test_user["password"])
        constructor_page.open()
        constructor_page.add_bun()
        constructor_page.add_sauce()
        constructor_page.place_order()
        # Ждем появления номера заказа
        constructor_page.wait_for_element_visible(constructor_page.locators.ORDER_NUMBER_MODAL)
        # Проверяем, что появился номер заказа
        assert constructor_page.order_number_is_visible(), \
            "Номер заказа не появился после оформления"