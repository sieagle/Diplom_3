import pytest
from data import Urls
from selenium import webdriver
from pages.main_page import MainPage

@pytest.fixture(params=["chrome"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
    else:
        driver = webdriver.Firefox()

    driver.maximize_window()
    driver.get(Urls.Url)
    login = MainPage(driver)
    login.login_in_system()

    yield driver
    driver.quit()