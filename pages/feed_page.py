import allure
from selenium.webdriver.support.wait import WebDriverWait

from locators.feed_page_locators import FeedPageLocators
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from urls import Urls


class FeedPage(BasePage):

    @allure.step('Открыть ленту заказов')
    def open_feed_page(self):
        self.open_page(Urls.FEED_URL)

    @allure.step('Перейти в раздел Конструктор')
    def click_constructor_link(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_LINK)

    def is_feed_title_visible(self):
        return self.is_element_visible(FeedPageLocators.FEED_TITLE)

    def get_total_orders_count(self):
        counter = self.get_text(FeedPageLocators.TOTAL_COUNTER)

        return int(counter.replace(' ', ''))

    def get_today_orders_count(self):
        counter = self.get_text(FeedPageLocators.TODAY_COUNTER)

        return int(counter.replace(' ', ''))

    def wait_total_orders_count_increased(self, counter_before):
        WebDriverWait(self.driver, self.WAIT_TIME).until(
            lambda driver: self.get_total_orders_count() > counter_before
        )

    def wait_today_orders_count_increased(self, counter_before):
        WebDriverWait(self.driver, self.WAIT_TIME).until(
            lambda driver: self.get_today_orders_count() > counter_before
        )

    def wait_order_in_work(self, order_number):
        WebDriverWait(self.driver, self.WAIT_TIME).until(
            lambda driver: self.is_order_in_work(order_number)
        )

    def is_order_in_work(self, order_number):
        return self.is_element_visible(
            FeedPageLocators.order_in_work_by_number(order_number)
        )