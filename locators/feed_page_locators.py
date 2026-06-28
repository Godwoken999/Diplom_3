from selenium.webdriver.common.by import By


class FeedPageLocators:
    FEED_TITLE = (
        By.XPATH,
        "//h1[text()='Лента заказов']"
    )

    TOTAL_COUNTER = (
        By.XPATH,
        "//p[contains(text(), 'Выполнено за все время') "
        "or contains(text(), 'Выполнено за всё время')]"
        "/following-sibling::p"
    )

    TODAY_COUNTER = (
        By.XPATH,
        "//p[contains(text(), 'Выполнено за сегодня')]"
        "/following-sibling::p"
    )

    @staticmethod
    def order_in_work_by_number(order_number):
        return (
            By.XPATH,
            f"//*[contains(text(), 'В работе')]"
            f"/following::*[contains(text(), '{order_number}')][1]"
        )