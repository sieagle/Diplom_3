from selenium.webdriver.common.by import By

class MainPageLocators:
    CONSTRUCTOR = (By.XPATH, "//p[text()='Конструктор']") #Кнопка конструктор
    PERSONAL_ACCOUNT = (By.XPATH, "//p[text()='Личный Кабинет']") #Кнопка личный кабинет
    LOGIN = (By.XPATH, "//button[text()='Войти в аккаунт']") #Кнопка логин
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']") #Кнопка ленты заказов
    
    ORDER_BASKET = (By.XPATH, '//ul[contains(@class,"BurgerConstructor_basket")]') #Конструктор(корзина) заказа
    MAKE_ORDER_BUTTON = (By.XPATH, '//button[text()="Оформить заказ"]') #Кнопка оформить заказ
    
    POPUP_STATUS_ORDER = (By.XPATH, './/div[@class ="Modal_modal__container__Wo2l_"]') #Всплывающее окно статуса заказа
    ORDER_STATUS_TEXT = (By.XPATH, '//p[text()="Ваш заказ начали готовить"]') #Текст статуса заказа
    DEFAULT_ORDER_NUMBER = (By.XPATH, '//h2[text()="9999"]') #Номер заказа дефолтный
    ORDER_NUMBER = (By.XPATH, '//*[contains(@class, "type_digits-large")]') #Номер заказа
    CLOSE_ORDER_STATUS_WINDOW = (By.XPATH, '//button[contains(@class,"close")]') #кнопка закрытия окна статуса заказа

    INGRIDIENT_BUN = (By.XPATH, '//img[@alt="Флюоресцентная булка R2-D3"]') #Флюоресцентная булка
    INGRIDIENT_BEEF = (By.XPATH, '//*[@href="/ingredient/61c0c5a71d1f82001bdaaa70"]') #Метеоритная котлета
    INGRIDIENT_BUN_DETAILS = (By.XPATH, "//section[contains(@class,'Modal_modal_opened')]//p[text()='Флюоресцентная булка R2-D3']") #Окно детали ингридиента "Флюоресцентная булка"
    DETAILS_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]") #Кнопка закрытия окна деталей ингридиента
    INGREDIENT_COUNTER = (By.XPATH, "//a[contains(@href, '/61c0c5a71d1f82001bdaaa70')]//p[(@class='counter_counter__num__3nue1')]") #Счетчик ингридиента мясо

class OrderPageLocators:
    ORDER_PAGE_LOGO = (By.XPATH, '//h1[text()="Лента заказов"]') #Логотип ленты заказов
    TOTAL_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p") #Заголовок все заказы
    TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p") #Заголовок сегодняшние зкаказы
    TEXT_ALL_ORDERS_COMPLETE_ALREADY = (By.XPATH, '//li[text()="Все текущие заказы готовы!"]')   #Заголовок текущие заказы
    CURRENT_ORDER_NUMBER = (By.XPATH, '//*[contains(@class,"orderListReady")]//li[contains(@class,"digits-default")]') #Номер заказа

class PersonalAccountLocators:
    EMAIL = (By.XPATH, "//label[text()='Email']/following-sibling::input") #Поле емаил
    PASSWORD = (By.XPATH, "//label[text()='Пароль']/following-sibling::input") #Поле пароль
    ENTERANCE_BUTTON = (By.XPATH, '//button[text()="Войти"]') #Кнопка войти
    ENTERANCE_TEXT = (By.XPATH, "//h2[text()='Вход']") #
