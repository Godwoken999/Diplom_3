from selenium.webdriver.common.by import By


class OrderModalLocators:
    MODAL = (
        By.XPATH,
        "//section[.//p[text()='идентификатор заказа']]"
    )

    ORDER_ACCEPTED_TEXT = (
        By.XPATH,
        "//p[text()='идентификатор заказа']"
    )

    ORDER_NUMBER = (
        By.XPATH,
        "//p[text()='идентификатор заказа']/preceding::h2[1]"
    )

    CLOSE_BUTTON = (
        By.XPATH,
        "//section[.//p[text()='идентификатор заказа']]"
        "//*[name()='svg']/ancestor::button"
    )