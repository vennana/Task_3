import allure


@allure.feature("Ингредиенты")
class TestIngredient:

    @allure.story("Просмотр ингредиента")
    @allure.title("Клик на ингредиент открывает окно с деталями")
    def test_ingredient_modal_opens(self, constructor_page):
        constructor_page.open()
        constructor_page.open_first_ingredient()
        # Проверяем, что модальное окно с деталями ингредиента открылось
        assert constructor_page.ingredient_modal_is_visible(), \
            "Модальное окно с деталями ингредиента не открылось"

    @allure.story("Просмотр ингредиента")
    @allure.title("Окно с деталями ингредиента закрывается крестиком")
    def test_ingredient_modal_closes(self, constructor_page):
        constructor_page.open()
        constructor_page.open_first_ingredient()
        constructor_page.close_modal()
        # Проверяем, что модальное окно закрылось
        assert constructor_page.ingredient_modal_is_closed(), \
            "Модальное окно с деталями ингредиента не закрылось"

    @allure.story("Конструктор")
    @allure.title("При добавлении булочки счётчик увеличивается")
    def test_bun_counter_increases(self, constructor_page):
        constructor_page.open()
        before = constructor_page.get_bun_counter()
        constructor_page.add_bun()
        # Проверяем, что счетчик увеличился
        assert constructor_page.bun_counter_increased(before), \
            f"Счетчик не увеличился: было {before}, стало {constructor_page.get_bun_counter()}"