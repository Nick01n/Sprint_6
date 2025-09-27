import pytest
import allure
from Pages.Main_scooter_page import MainScooterPage
from Data import Customers

@allure.feature("Главная страница Самокат")
class TestMainScooterPage:

    @allure.title('Проверка текста ответа на вопрос FAQ')
    @pytest.mark.parametrize('q_number, a_number, expected_answer',
                             [(int(q), int(a), text) for q, a, text in Customers.faq_data])
    def test_faq_answer_text(self, driver, q_number, a_number, expected_answer):
        main_page = MainScooterPage(driver)
        with allure.step("Прокручиваем страницу до блока вопросов FAQ"):
            main_page.scroll_for_list_question()
        with allure.step(f"Кликаем на вопрос с номером {q_number}"):
            main_page.click_question(q_number)
        with allure.step(f"Проверяем текст ответа для вопроса {a_number}"):
            assert main_page.check_answer_text(a_number) == expected_answer

    @allure.title('Проверка кнопки логотипа Самокат')
    def test_button_logo_scooter(self, driver):
        main_page = MainScooterPage(driver)
        with allure.step("Кликаем кнопку 'Заказать' в шапке"):
            main_page.click_button_order_header()
        with allure.step("Кликаем на логотип Самокат"):
            main_page.click_button_scooter()
        with allure.step("Проверяем, что текущий URL соответствует главной странице"):
            assert main_page.check_url_home_page_scooter()

    @allure.title('Проверка логотипа Яндекс и перехода на Dzen')
    def test_logo_yandex(self, driver):
        main_page = MainScooterPage(driver)
        with allure.step("Кликаем на логотип Яндекс"):
            main_page.click_logo_yandex()
        with allure.step("Переключаемся на новое окно Dzen"):
            main_page.open_window_dzen()
        with allure.step("Проверяем, что текущий URL соответствует странице Dzen"):
            assert main_page.check_url_page_yandex()
