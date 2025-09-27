import pytest
import allure
from selenium import webdriver
from URLS import Web_URLS

@pytest.fixture(scope='function')
def driver():
    # Шаг Allure
    with allure.step("Открываем браузер Firefox и переходим на главную страницу"):
        driver = webdriver.Firefox()
        driver.maximize_window()
        driver.implicitly_wait(5)  # неявное ожидание
        driver.get(Web_URLS.URL_MAIN_PAGES)
        yield driver
        driver.quit()
