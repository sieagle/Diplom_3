import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import Urls

class TestHeader:
    @allure.title('Переход в "Конструктор"')
    def test_click_on_constructor_button(self, driver):
        constructor_button = MainPage(driver)
        constructor_button.click_order_button()
        constructor_button.click_constructor_button()
        constructor_button.wait_url_constructor()
        current_url = constructor_button.get_current_url()
        assert current_url == Urls.Url

    @allure.title('Переход в ленту заказов')
    def test_move_to_orders(self, driver):
        orders_button = MainPage(driver)
        url_orders = OrderPage(driver)
        orders_button.click_order_button()
        url_orders.wait_url_orders()
        current_url = orders_button.get_current_url()
        assert current_url == Urls.Order_url

class TestMainPage:
    @allure.title('Появление всплывающего окна с деталями ингридиента при клике на ингридиент')
    def test_popup_with_details(self, driver):
        popup = MainPage(driver)
        popup.click_ingridient()
        popup.wait_for_popup_details_ingredients()
        details_window = popup.find_popup_details_window()
        assert details_window.is_displayed()

    @allure.title('Закрытие окна с деталями ингридиента при клике на крестик')
    def test__close_popup_with_details_click_cross(self, driver):
        popup = MainPage(driver)
        popup.click_ingridient()
        popup.wait_for_popup_details_ingredients()
        popup.check_details_window_closed_click_cross()
        popup.check_invisible_popup_details_ingredients()
        details_window = popup.check_invisible_popup_details_ingredients()
        assert details_window.is_displayed() is False 

    @allure.title('Увеличение счетчика ингредиента')
    def test_change_ingredient_counter(self, driver):
        ingredient = MainPage(driver)
        ingredient.add_ingridient_to_order_basket()
        ingredient.wait_for_ingredient_count_changing()
        quantity = ingredient.check_counter_of_ingredients()
        assert quantity == '1'