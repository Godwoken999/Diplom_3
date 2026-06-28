import allure

from pages.feed_page import FeedPage
from pages.main_page import MainPage


@allure.feature('Лента заказов')
class TestFeed:

    @allure.title('При создании заказа счётчик Выполнено за всё время увеличивается')
    def test_total_orders_counter_increases_after_order_creation(
            self,
            authorized_driver
    ):
        feed_page = FeedPage(authorized_driver)
        main_page = MainPage(authorized_driver)

        feed_page.open_feed_page()
        counter_before = feed_page.get_total_orders_count()
        feed_page.click_constructor_link()
        main_page.create_order()
        main_page.close_order_modal()
        feed_page.open_feed_page()
        feed_page.wait_total_orders_count_increased(counter_before)
        counter_after = feed_page.get_total_orders_count()

        assert counter_after > counter_before

    @allure.title('При создании заказа счётчик Выполнено за сегодня увеличивается')
    def test_today_orders_counter_increases_after_order_creation(
            self,
            authorized_driver
    ):
        feed_page = FeedPage(authorized_driver)
        main_page = MainPage(authorized_driver)

        feed_page.open_feed_page()
        counter_before = feed_page.get_today_orders_count()
        feed_page.click_constructor_link()
        main_page.create_order()
        main_page.close_order_modal()
        feed_page.open_feed_page()
        feed_page.wait_today_orders_count_increased(counter_before)
        counter_after = feed_page.get_today_orders_count()

        assert counter_after > counter_before

    @allure.title('После оформления заказа его номер появляется в разделе В работе')
    def test_created_order_number_appears_in_work_section(
            self,
            authorized_driver
    ):
        feed_page = FeedPage(authorized_driver)
        main_page = MainPage(authorized_driver)

        main_page.open_main_page()
        main_page.create_order()
        order_number = main_page.get_order_number_from_modal()
        main_page.close_order_modal()
        feed_page.open_feed_page()
        feed_page.wait_order_in_work(order_number)

        assert feed_page.is_order_in_work(order_number)