import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Locators.Main_page import Main_Locator
from selenium.webdriver.common.by import By
from Pages.Base_scooter_page import BaseScooterPage
from URLS import Web_URLS


class MainScooterPage(BaseScooterPage):

    def __init__(self, driver):
        super().__init__(driver)  # сохраняем driver как self.driver
    # --- Работа с блоком вопросов (FAQ) ---

    @allure.step("Прокручиваем страницу до списка вопросов")
    def scroll_for_list_question(self):
        # Скроллим к списку вопросов FAQ
        self.scroll_on_element(Main_Locator.LIST_QUESTION)


    @allure.step('Кликаем по конкретному вопросу')
    def click_question(self, faq_number):
        # Клик по вопросу с заданным индексом
        faq_locator = Main_Locator.faq_number(faq_number)
        self.click_on_element(faq_locator)


    @allure.step('Получить текст ответа для вопроса по индексу')
    def check_answer_text(self, answer_number):
        # Получаем текст ответа из раскрытого элемента
        self.answer_locator = Main_Locator.answer_number(answer_number)
        return self.get_text_on_element(self.answer_locator)


    # --- Кнопки на главной странице ---

    @allure.step('Нажимаем кнопку "Заказать" в шапке')
    def click_button_order_header(self):
        self.click_on_element(Main_Locator.BUTTON_ORDER_HEADER)


    @allure.step('Нажимаем логотип "Самокат"')
    def click_button_scooter(self):
        self.click_on_element(Main_Locator.BUTTON_LOGO_SCOOTER)


    @allure.step("Проверяем URL главной страницы")
    def check_url_home_page_scooter(self):
        # Сравниваем текущий URL с ожидаемым
        actual_url = self.check_url()
        expected_result = Web_URLS.URL_MAIN_PAGES
        return actual_url == expected_result


    @allure.step('Кликаем логотип Яндекс')
    def click_logo_yandex(self):
        self.click_on_element(Main_Locator.BUTTON_LOGO_YNDEX)


    @allure.step('Переключаемся на окно Dzen')
    def open_window_dzen(self):
        self.open_window()


    @allure.step("Проверяем URL страницы Dzen")
    def check_url_page_yandex(self):
        expected_result = Web_URLS.URL_PAGE_DZEN
        try:
            WebDriverWait(self.driver, 10).until(EC.url_contains(expected_result))
            actual_url = self.check_url()
            return expected_result in actual_url
        except:
            return False
    
    
