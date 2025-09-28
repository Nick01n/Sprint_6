import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    ElementClickInterceptedException,
    TimeoutException,
    NoSuchElementException
)

class BaseScooterPage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Подождать загрузки элемента')
    def wait_for_element(self, locator, timeout=10):
        # Ждём, пока элемент станет видимым
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Прокручиваем страницу до элемента {locator}")
    def scroll_on_element(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    @allure.step('Клик по элементу {locator}')
    def click_on_element(self, locator):
        try:
        # Ждём, пока элемент станет кликабельным
            element = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))
            element.click()
        except ElementClickInterceptedException:
        # Если элемент перекрыт — прокрутим и попробуем снова
            self.scroll_on_element(locator)
            element = WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(locator))
            try:
                element.click()
            except ElementClickInterceptedException:
            # Последняя попытка через JS
                self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Получить текст элемента")
    def get_text_on_element(self, locator):
        return self.driver.find_element(*locator).text

    @allure.step("Проверяем текущий URL")
    def check_url(self):
        return self.driver.current_url

    @allure.step("Переключаемся на новое окно")
    def open_window(self):
        original_window = self.driver.current_window_handle
        for window in self.driver.window_handles:
            if window != original_window:
                self.driver.switch_to.window(window)
                break   # выходим после переключения

    @allure.step('Заполняем поле')
    def send_keys_input(self, locator, keys):
        self.driver.find_element(*locator).send_keys(keys)

    @allure.step('Проверка наличия элемента {locator}')
    def is_element_present(self, locator):
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False
        
    # FIX: универсальный метод ожидания URL
    @allure.step("Ждём пока URL будет содержать текст")
    def wait_url_contains(self, substring, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.url_contains(substring))
        return self.driver.current_url
