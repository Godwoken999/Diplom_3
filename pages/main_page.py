import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait

from data import Ingredients
from locators.main_page_locators import MainPageLocators
from locators.order_modal_locators import OrderModalLocators
from pages.base_page import BasePage
from urls import Urls


class MainPage(BasePage):

    @allure.step('Открыть главную страницу')
    def open_main_page(self):
        self.open_page(Urls.BASE_URL)

    @allure.step('Перейти в раздел Конструктор')
    def click_constructor_link(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_LINK)

    @allure.step('Перейти в раздел Лента заказов')
    def click_feed_link(self):
        self.click_element(MainPageLocators.FEED_LINK)

    def is_constructor_title_visible(self):
        return self.is_element_visible(MainPageLocators.CONSTRUCTOR_TITLE)

    @allure.step('Открыть карточку ингредиента')
    def click_ingredient(self, ingredient_name):
        self.click_element(
            MainPageLocators.ingredient_card_by_name(ingredient_name)
        )

    def get_ingredient_counter(self, ingredient_name):
        try:
            counter = self.find_element(
                MainPageLocators.ingredient_counter_by_name(ingredient_name)
            )
            return int(counter.text)
        except TimeoutException:
            return 0

    def wait_ingredient_counter_more_than_zero(self, ingredient_name):
        WebDriverWait(self.driver, self.WAIT_TIME).until(
            lambda driver: self.get_ingredient_counter(ingredient_name) > 0
        )

    @allure.step('Добавить ингредиент в заказ')
    def add_ingredient_to_order(self, ingredient_name):
        if ingredient_name == Ingredients.BUN_NAME:
            target_locator = MainPageLocators.BUN_DROP_AREA
        else:
            target_locator = MainPageLocators.INGREDIENT_DROP_AREA

        self.drag_and_drop(
            MainPageLocators.ingredient_card_by_name(ingredient_name),
            target_locator
        )

    @allure.step('Оформить заказ')
    def create_order(self):
        self.add_ingredient_to_order(Ingredients.BUN_NAME)
        self.wait_ingredient_counter_more_than_zero(Ingredients.BUN_NAME)

        self.add_ingredient_to_order(Ingredients.SAUCE_NAME)
        self.wait_ingredient_counter_more_than_zero(Ingredients.SAUCE_NAME)

        self.click_element(MainPageLocators.ORDER_BUTTON)
        self.find_element(OrderModalLocators.ORDER_ACCEPTED_TEXT)

    def get_order_number_from_modal(self):
        WebDriverWait(self.driver, self.WAIT_TIME).until(
            lambda driver: self.get_text(OrderModalLocators.ORDER_NUMBER).isdigit()
            and self.get_text(OrderModalLocators.ORDER_NUMBER) != '9999'
        )

        return self.get_text(OrderModalLocators.ORDER_NUMBER)

    @allure.step('Закрыть окно оформленного заказа')
    def close_order_modal(self):
        self.click_element(OrderModalLocators.CLOSE_BUTTON)
        self.is_element_not_visible(OrderModalLocators.MODAL)