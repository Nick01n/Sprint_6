from selenium.webdriver.common.by import By

# --- Поля ввода данных клиента ---
INPUT_NAME    = (By.CSS_SELECTOR, "input[placeholder='* Имя']")
INPUT_SURNAME = (By.CSS_SELECTOR, "input[placeholder='* Фамилия']")
INPUT_ADDRESS = (By.CSS_SELECTOR, "input[placeholder='* Адрес: куда привезти заказ']")
INPUT_METRO   = (By.CSS_SELECTOR, "input[placeholder='* Станция метро']")
INPUT_PHONE   = (By.CSS_SELECTOR, "input[placeholder='* Телефон: на него позвонит курьер']")
INPUT_DATE    = (By.CSS_SELECTOR, "input[placeholder='* Когда привезти самокат']")

# --- Поля выбора параметров аренды ---
INPUT_RENTAL_PERIOD      = (By.CSS_SELECTOR, ".Dropdown-control")   # открытие выпадающего списка
INPUT_COLOR_SCOOTER_BLACK = (By.ID, "black")
INPUT_COLOR_SCOOTER_GREY  = (By.ID, "grey")

# --- Пункты выпадающего списка срока аренды ---
DROP_DOWN_DAY       = (By.XPATH, "//div[contains(@class,'Dropdown-option') and text()='сутки']")
DROP_DOWN_TWO_DAYS  = (By.XPATH, "//div[contains(@class,'Dropdown-option') and text()='двое суток']")

# --- Кнопки навигации и подтверждения заказа ---
BUTTON_NEXT  = (By.CSS_SELECTOR, ".Button_Button__ra12g.Button_Middle__1CSJM")
BUTTON_ORDER = (By.XPATH, "//button[contains(@class,'Button_Middle__1CSJM') and text()='Заказать']")
BUTTON_YES   = (By.XPATH, "//button[contains(@class,'Button_Middle__1CSJM') and text()='Да']")

# --- Сообщение об успешном оформлении заказа ---
SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".Order_Modal__YZ-d3")
