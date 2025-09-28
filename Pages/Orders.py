import allure
from Locators.Main_page import Main_Locator
from Locators import Order_page
from Pages.Base_scooter_page import BaseScooterPage
from Data import Customers
from selenium.webdriver.common.keys import Keys

class PageScootersOrder(BaseScooterPage):

    def __init__(self, driver):
        super().__init__(driver)   # FIX: теперь вызываем super, не сохраняем driver вручную

    # --- Кнопки "Заказать" ---
    @allure.step("Кликаем по кнопке 'Заказать' в шапке")
    def click_order_button_header(self):
        self.click_on_element(Main_Locator.BUTTON_ORDER_HEADER)

    @allure.step("Кликаем по кнопке 'Заказать' на странице")
    def click_order_button_body(self):
        self.click_on_element(Main_Locator.BUTTON_ORDER_BODY)

    @allure.step("Прокручиваем до кнопки 'Заказать' на странице")
    def scroll_order_button_body(self):
        self.scroll_on_element(Main_Locator.BUTTON_ORDER_BODY)

    # --- Заполнение первой формы заказа ---
    @allure.step("Заполняем первую форму заказа")
    def set_order(self, user):
        self.send_keys_input(Order_page.INPUT_NAME, user['name'])
        self.send_keys_input(Order_page.INPUT_SURNAME, user['surname'])
        self.send_keys_input(Order_page.INPUT_ADDRESS, user['address'])

        # Выбор станции метро
        self.click_on_element(Order_page.INPUT_METRO)
        self.send_keys_input(Order_page.INPUT_METRO, user['metro_station'])
        self.send_keys_input(Order_page.INPUT_METRO, Keys.DOWN)
        self.send_keys_input(Order_page.INPUT_METRO, Keys.ENTER)

        self.send_keys_input(Order_page.INPUT_PHONE, user['phone'])
        self.click_on_element(Order_page.BUTTON_NEXT)

    # --- Заполнение второй формы (аренда) ---
    @allure.step("Заполняем вторую форму заказа (дата, срок, цвет)")
    def order_rental(self, user):
        self.send_keys_input(Order_page.INPUT_DATE, user['date'])
        self.send_keys_input(Order_page.INPUT_DATE, Keys.ENTER)

        self.click_on_element(Order_page.INPUT_RENTAL_PERIOD)
        self.click_on_element(Order_page.DROP_DOWN_DAY)  # срок аренды: 1 день

        # Выбор цвета самоката
        self.click_on_element(Order_page.INPUT_COLOR_SCOOTER_BLACK)
        self.click_on_element(Order_page.BUTTON_ORDER)  # подтвердить заказ

    # --- Подтверждение заказа ---
    @allure.step("Кликаем по кнопке 'Да' для подтверждения")
    def click_button_yes(self):
        self.click_on_element(Order_page.BUTTON_YES)

    # --- Проверка успешного заказа ---
    @allure.step('Проверяем сообщение об успешном оформлении заказа')
    def check_success_message(self):
        return self.is_element_present(Order_page.SUCCESS_MESSAGE)
