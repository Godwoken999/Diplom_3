import allure

from locators.ingredient_modal_locators import IngredientModalLocators
from pages.base_page import BasePage


class IngredientModal(BasePage):

    def is_modal_opened(self):
        return self.is_element_visible(IngredientModalLocators.MODAL_TITLE)

    @allure.step('Закрыть окно деталей ингредиента')
    def close_modal(self):
        self.click_element(IngredientModalLocators.CLOSE_BUTTON)

    def is_modal_closed(self):
        return self.is_element_not_visible(IngredientModalLocators.MODAL)