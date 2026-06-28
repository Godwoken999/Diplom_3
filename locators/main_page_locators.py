from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_LINK = (
        By.XPATH,
        "//a[.//p[text()='Конструктор']]"
    )

    FEED_LINK = (
        By.XPATH,
        "//a[contains(@href, '/feed')]"
    )

    CONSTRUCTOR_TITLE = (
        By.XPATH,
        "//h1[text()='Соберите бургер']"
    )

    ORDER_BUTTON = (
        By.XPATH,
        "//button[text()='Оформить заказ']"
    )

    BUN_DROP_AREA = (
        By.XPATH,
        "//div[contains(@class, 'constructor-element_pos_top')]"
    )

    INGREDIENT_DROP_AREA = (
        By.XPATH,
        "//div[contains(@class, 'BurgerConstructor_basket__container')]"
    )

    @staticmethod
    def ingredient_card_by_name(name):
        return (
            By.XPATH,
            f"//a[@draggable='true' and .//p[text()='{name}']]"
        )

    @staticmethod
    def ingredient_counter_by_name(name):
        return (
            By.XPATH,
            f"//a[@draggable='true' and .//p[text()='{name}']]"
            f"//p[contains(@class, 'counter_counter__num')]"
        )