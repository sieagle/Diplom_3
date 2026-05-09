import allure
from locators import MainPageLocators, PersonalAccountLocators
from data import Urls, User
from pages.base_page import BasePage

class MainPage(BasePage):

    @allure.step('Вход в личный кабинет')
    def login_in_system(self):
        self.find_locator(MainPageLocators.LOGIN)
        self.click_element(MainPageLocators.LOGIN)
        self.wait_for_visibility(PersonalAccountLocators.ENTERANCE_BUTTON)
        self.find_locator(PersonalAccountLocators.EMAIL).send_keys(User.mail)
        self.find_locator(PersonalAccountLocators.PASSWORD).send_keys(User.password)
        self.find_locator(PersonalAccountLocators.ENTERANCE_BUTTON)
        self.click_element(PersonalAccountLocators.ENTERANCE_BUTTON)
        self.wait_for_visibility(MainPageLocators.MAKE_ORDER_BUTTON)

    @allure.step('Клик по кнопке конструктор')
    def click_constructor_button(self):
        return self.click_element(MainPageLocators.CONSTRUCTOR)
    
    @allure.step('Ожидание url страницы конструктор')  
    def wait_url_constructor(self):
        return self.wait_for_url(Urls.Url)
    
    @allure.step('Клик по кнопке лента заказов')    
    def click_order_button(self):
        return self.click_element(MainPageLocators.ORDER_FEED_BUTTON)
    
    @allure.step('Клик по ингридиенту')
    def click_ingridient(self):
        return self.click_element(MainPageLocators.INGRIDIENT_BUN)
    
    @allure.step('Ожидание открытия окна с деталями ингридиента')
    def wait_for_popup_details_ingredients(self):    
        return self.wait_for_visibility(MainPageLocators.INGRIDIENT_BUN_DETAILS)
    
    @allure.step('Поиск окна с деталями ингридиента')
    def find_popup_details_window(self):
        return self.wait_for_visibility(MainPageLocators.INGRIDIENT_BUN_DETAILS)

    @allure.step('Закрытие окна с деталями')
    def check_details_window_closed_click_cross(self):
        return self.click_element(MainPageLocators.DETAILS_CLOSE_BUTTON)
    
    @allure.step('Проверка успешного закрытия усплывающего окна')
    def check_invisible_popup_details_ingredients(self):    
        return self.check_close_element(MainPageLocators.POPUP_STATUS_ORDER)
    
    @allure.step('Добавление мясной котлеты в корзину')
    def add_ingridient_to_order_basket(self):
        return self.drag_and_drop_ingredient(MainPageLocators.INGRIDIENT_BEEF , MainPageLocators.ORDER_BASKET)

    @allure.step('Получение количества добавленного ингридиента')
    def check_counter_of_ingredients(self):
        return self.get_text_of_element(MainPageLocators.INGREDIENT_COUNTER)    

    @allure.step('Ожидание увеличения счетчика ингредиента')
    def wait_for_ingredient_count_changing(self):    
        return self.wait_for_visibility(MainPageLocators.INGREDIENT_COUNTER)
    
    @allure.step('Создание и получение номера заказа')
    def make_order_and_get_order_number(self):
        self.drag_and_drop_ingredient(MainPageLocators.INGRIDIENT_BUN, MainPageLocators.ORDER_BASKET)
        self.drag_and_drop_ingredient(MainPageLocators.INGRIDIENT_BEEF, MainPageLocators.ORDER_BASKET)
        self.click_element(MainPageLocators.MAKE_ORDER_BUTTON)
        self.wait_for_visibility(MainPageLocators.POPUP_STATUS_ORDER)
        self.check_close_element(MainPageLocators.DEFAULT_ORDER_NUMBER)
        order_number = self.get_text_of_element(MainPageLocators.ORDER_NUMBER)
        self.click_element(MainPageLocators.CLOSE_ORDER_STATUS_WINDOW)
        return order_number
    
    @allure.step('Ожидание кликабельности кнопки лента заказов')
    def wait_for_click_order_feed_button (self):
        return self.wait_for_clickable(MainPageLocators.ORDER_FEED_BUTTON)

    

    

    

