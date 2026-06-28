from selenium.webdriver.common.by import By


class IngredientModalLocators:
    MODAL = (
        By.XPATH,
        "//section[.//h2[text()='Детали ингредиента']]"
    )

    MODAL_TITLE = (
        By.XPATH,
        "//h2[text()='Детали ингредиента']"
    )

    CLOSE_BUTTON = (
        By.XPATH,
        "//section[.//h2[text()='Детали ингредиента']]"
        "//*[name()='svg']/ancestor::button"
    )