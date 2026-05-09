import allure
from locators import MainPageLocators, OrderPageLocators
from data import Urls
from pages.base_page import BasePage


class OrderPage(BasePage):

    @allure.step('Клик по кнопке лента заказов')
    def click_order_feed_button (self):
        return self.click_element(MainPageLocators.ORDER_FEED_BUTTON)
    
    @allure.step('Ожидание url ленты заказов')
    def wait_url_orders(self):
        return self.wait_for_url(Urls.Order_url)
    
    @allure.step('Ожидание количества заказов за все время')
    def wait_for_counter_of_orders_total(self):
        return self.wait_for_visibility(OrderPageLocators.TOTAL_COUNTER)
    
    @allure.step('Получение количества заказов за все время')
    def check_for_counter_number_total(self):
        return self.get_text_of_element(OrderPageLocators.TOTAL_COUNTER) 
    
    @allure.step('Ожидание количества заказов за все сегодня')
    def wait_for_counter_of_orders_today(self):
        return self.wait_for_visibility(OrderPageLocators.TODAY_COUNTER)

    @allure.step('Получение количества заказов за сегодня')
    def check_for_counter_number_today(self):
        return self.get_text_of_element(OrderPageLocators.TODAY_COUNTER) 
    
    @allure.step('Ожидание исчезновения надписи "Все текущие заказы готовы" ')
    def check_invisible_all_orders_are_ready(self):    
        return self.check_close_element(OrderPageLocators.TEXT_ALL_ORDERS_COMPLETE_ALREADY) 
    
    @allure.step('Ожидание номера заказа в разделе В работе')
    def wait_for_number_of_order_in_work(self):    
        return self.wait_for_visibility(OrderPageLocators.CURRENT_ORDER_NUMBER)
    
    @allure.step('Ожидание номера заказа в разделе В работе')
    def check_number_of_order_in_work(self):    
        return self.get_text_of_element(OrderPageLocators.CURRENT_ORDER_NUMBER)
    
    
