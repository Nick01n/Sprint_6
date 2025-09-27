from selenium.webdriver.common.by import By



# Поля ввода данных клиента
INPUT_NAME = (By.CSS_SELECTOR, '.Order_Form__17u6u > div:nth-child(1) > input:nth-child(1)')
INPUT_SURNAME = (By.CSS_SELECTOR, "div.Input_InputContainer__3NykH:nth-child(2) > input:nth-child(1)")
INPUT_ADRESS = (By.CSS_SELECTOR, 'div.Input_InputContainer__3NykH:nth-child(3) > input:nth-child(1)')
INPUT_METRO = (By.CSS_SELECTOR, '.select-search__input')
INPUT_PHONE = (By.CSS_SELECTOR, 'div.Input_InputContainer__3NykH:nth-child(5) > input:nth-child(1)')
INPUT_DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")


# Поля выбора параметров аренды
INPUT_RENTAL_PERIOD = (By.CSS_SELECTOR, '.Dropdown-control')
INPUT_COLOR_SCOOTER_BLACK = (By.ID, 'black')
INPUT_COLOR_SCOOTER_GREY = (By.ID, 'grey')


# Пункты выпадающего списка срока аренды
DROP_DOWN_DAY = (By.CSS_SELECTOR, 'div.Dropdown-option:nth-child(1)')
DROP_DOWN_TWO_DAYS = (By.CSS_SELECTOR, 'div.Dropdown-option:nth-child(2)')


# Кнопки навигации и подтверждения заказа
BUTTON_NEXT = (By.CSS_SELECTOR, '.Button_Middle__1CSJM')
BUTTON_ORDER = (By.CSS_SELECTOR, 'button.Button_Middle__1CSJM:nth-child(2)')
BUTTON_YES = (By.CSS_SELECTOR, 'div.Order_Buttons__1xGrp:nth-child(2) > button:nth-child(2)')


# Сообщение об успешном оформлении заказа
SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".Order_Modal__YZ-d3")