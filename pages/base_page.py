import allure
from selenium.common.exceptions import (
    TimeoutException,
    ElementClickInterceptedException,
    StaleElementReferenceException
)
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    WAIT_TIME = 20

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открыть страницу')
    def open_page(self, url):
        self.driver.get(url)

    @allure.step('Обновить страницу')
    def refresh_page(self):
        self.driver.refresh()

    @allure.step('Установить токены пользователя в localStorage')
    def set_user_tokens_to_local_storage(self, access_token, refresh_token):
        self.driver.execute_script(
            'window.localStorage.setItem("accessToken", arguments[0]);',
            access_token
        )
        self.driver.execute_script(
            'window.localStorage.setItem("refreshToken", arguments[0]);',
            refresh_token
        )

    def find_element(self, locator):
        return WebDriverWait(self.driver, self.WAIT_TIME).until(
            expected_conditions.visibility_of_element_located(locator)
        )

    def find_clickable_element(self, locator):
        return WebDriverWait(self.driver, self.WAIT_TIME).until(
            expected_conditions.element_to_be_clickable(locator)
        )

    def wait_until(self, condition):
        return WebDriverWait(self.driver, self.WAIT_TIME).until(condition)

    def scroll_to_element(self, element):
        self.driver.execute_script(
            'arguments[0].scrollIntoView({block: "center"});',
            element
        )

    @allure.step('Кликнуть по элементу')
    def click_element(self, locator):
        element = self.find_clickable_element(locator)
        self.scroll_to_element(element)

        try:
            element.click()
        except (ElementClickInterceptedException, StaleElementReferenceException):
            element = self.find_element(locator)
            self.driver.execute_script('arguments[0].click();', element)

    def get_text(self, locator):
        return self.find_element(locator).text

    def get_current_url(self):
        return self.driver.current_url

    def is_element_visible(self, locator):
        try:
            self.find_element(locator)
            return True
        except TimeoutException:
            return False

    def is_element_not_visible(self, locator):
        try:
            WebDriverWait(self.driver, self.WAIT_TIME).until(
                expected_conditions.invisibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    @allure.step('Перетащить элемент')
    def drag_and_drop(self, source_locator, target_locator):
        source = self.find_element(source_locator)
        target = self.find_element(target_locator)

        self.driver.execute_script(
            """
            const source = arguments[0];
            const target = arguments[1];

            const dataTransfer = new DataTransfer();

            source.dispatchEvent(new DragEvent('dragstart', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            }));

            target.dispatchEvent(new DragEvent('dragenter', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            }));

            target.dispatchEvent(new DragEvent('dragover', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            }));

            target.dispatchEvent(new DragEvent('drop', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            }));

            source.dispatchEvent(new DragEvent('dragend', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            }));
            """,
            source,
            target
        )