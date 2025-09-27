import pytest
import allure
from Pages.Orders import PageScootersOrder
from Data import Customers

@allure.feature("Страница заказа Самокат")
class TestOrderPage:

    @pytest.mark.parametrize('user_data', [Customers.customers_1])
    @allure.title('Проверка появления окна заказа для customers_1')
    def test_pop_up_window_order_user_1(self, driver, user_data):
        order_page = PageScootersOrder(driver)
        with allure.step("Нажимаем кнопку 'Заказать' в шапке сайта"):
            order_page.click_order_button_header()
        with allure.step("Заполняем первую форму с данными пользователя"):
            order_page.set_order(user_data)
        with allure.step("Заполняем вторую форму заказа (аренда, цвет, срок)"):
            order_page.order_rental(user_data)
        with allure.step("Подтверждаем заказ кнопкой 'Да'"):
            order_page.click_button_yes()
        with allure.step("Проверяем отображение сообщения об успешном заказе"):
            assert order_page.check_success_message()

    @pytest.mark.parametrize('user_data', [Customers.customers_2])
    @allure.title('Проверка появления окна заказа для customers_2')
    def test_pop_up_window_order_user_2(self, driver, user_data):
        order_page = PageScootersOrder(driver)
        with allure.step("Скроллим до кнопки 'Заказать' на странице"):
            order_page.scroll_order_button_body()
        with allure.step("Нажимаем кнопку 'Заказать' на странице"):
            order_page.click_order_button_body()
        with allure.step("Заполняем первую форму с данными пользователя"):
            order_page.set_order(user_data)
        with allure.step("Заполняем вторую форму заказа (аренда, цвет, срок)"):
            order_page.order_rental(user_data)
        with allure.step("Подтверждаем заказ кнопкой 'Да'"):
            order_page.click_button_yes()
        with allure.step("Проверяем отображение сообщения об успешном заказе"):
            assert order_page.check_success_message()
