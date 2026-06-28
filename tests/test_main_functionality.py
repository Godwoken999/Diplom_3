import allure

from data import Ingredients
from pages.feed_page import FeedPage
from pages.ingredient_modal import IngredientModal
from pages.main_page import MainPage
from urls import Urls


@allure.feature('Основная функциональность')
class TestMainFunctionality:

    @allure.title('Переход по клику на Конструктор')
    def test_click_constructor_link_opens_constructor(self, driver):
        feed_page = FeedPage(driver)
        main_page = MainPage(driver)

        feed_page.open_feed_page()
        feed_page.click_constructor_link()

        assert main_page.is_constructor_title_visible()

    @allure.title('Переход по клику на Лента заказов')
    def test_click_feed_link_opens_feed(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_feed_link()

        assert Urls.FEED_URL in main_page.get_current_url()

    @allure.title('Клик по ингредиенту открывает окно деталей')
    def test_click_ingredient_opens_details_modal(self, driver):
        main_page = MainPage(driver)
        ingredient_modal = IngredientModal(driver)

        main_page.open_main_page()
        main_page.click_ingredient(Ingredients.SAUCE_NAME)

        assert ingredient_modal.is_modal_opened()

    @allure.title('Окно деталей ингредиента закрывается кликом по крестику')
    def test_close_ingredient_modal_by_cross(self, driver):
        main_page = MainPage(driver)
        ingredient_modal = IngredientModal(driver)

        main_page.open_main_page()
        main_page.click_ingredient(Ingredients.SAUCE_NAME)
        ingredient_modal.close_modal()

        assert ingredient_modal.is_modal_closed()

    @allure.title('При добавлении ингредиента счётчик увеличивается')
    def test_add_ingredient_increases_counter(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        counter_before = main_page.get_ingredient_counter(
            Ingredients.BUN_NAME
        )
        main_page.add_ingredient_to_order(Ingredients.BUN_NAME)
        main_page.wait_ingredient_counter_more_than_zero(Ingredients.BUN_NAME)
        counter_after = main_page.get_ingredient_counter(
            Ingredients.BUN_NAME
        )

        assert counter_after > counter_before