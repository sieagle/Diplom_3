import allure
from pages.order_page import OrderPage
from pages.main_page import MainPage
from data import *

class TestOrderFeedPage:

    @allure.title('Проверка, что при создании нового заказа счётчик «Выполнено за всё время» увеличивается')
    def test_count_all_times_changed(self, driver):
        order = OrderPage(driver)
        constructor_button = MainPage(driver)
        order.click_order_feed_button()
        order.wait_url_orders()
        order.wait_for_counter_of_orders_total()
        befor_count = order.check_for_counter_number_total()
        constructor_button.click_constructor_button()
        constructor_button.wait_url_constructor()
        constructor_button.make_order_and_get_order_number()
        constructor_button.wait_for_click_order_feed_button()
        constructor_button.click_order_button()
        order.wait_url_orders()
        order.wait_for_counter_of_orders_total()
        new_count = order.check_for_counter_number_total()
        assert new_count > befor_count

    @allure.title('Проверка, что при создании нового заказа счётчик «Выполнено за сегодня» увеличивается')
    def test_count_today_changed(self, driver):
        order = OrderPage(driver)
        constructor_button = MainPage(driver)
        order.click_order_feed_button()
        order.wait_url_orders()
        order.wait_for_counter_of_orders_today()
        befor_count = order.check_for_counter_number_today()
        constructor_button.click_constructor_button()
        constructor_button.wait_url_constructor()
        constructor_button.make_order_and_get_order_number()
        constructor_button.wait_for_click_order_feed_button()
        constructor_button.click_order_button()
        order.wait_url_orders()
        order.wait_for_counter_of_orders_today()
        new_count = order.check_for_counter_number_today()
        assert new_count > befor_count

    @allure.title('после оформления заказа его номер появляется в разделе «В работе»')
    def test_current_order_number_in_work(self, driver):
        order = OrderPage(driver)
        constructor_button = MainPage(driver)
        order_number = constructor_button.make_order_and_get_order_number()
        constructor_button.click_order_button()
        order.wait_url_orders()
        order.check_invisible_all_orders_are_ready()
        order.wait_for_number_of_order_in_work()
        order.check_number_of_order_in_work()
        in_work = order.check_number_of_order_in_work()
        assert (f'0{order_number}') == in_work