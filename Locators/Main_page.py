from selenium.webdriver.common.by import By




class Main_Locator:

    # Список всех вопросов FAQ (аккордеон)
    LIST_QUESTION = (By.CLASS_NAME, "accordion")

    # Шаблоны CSS-селекторов для конкретного вопроса/ответа по номеру
    faq_question = "#accordion__heading-{}"
    faq_answer = "#accordion__panel-{}"


    # Кнопки на главной странице
    BUTTON_ORDER_HEADER = (By.CSS_SELECTOR, '.Header_Nav__AGCXC > button:nth-child(1)')
    BUTTON_ORDER_BODY = (By.CLASS_NAME, 'Button_Button__ra12g')
    BUTTON_LOGO_SCOOTER = (By.CLASS_NAME, 'Header_LogoScooter__3lsAR')
    BUTTON_LOGO_YNDEX = (By.CLASS_NAME, 'Header_LogoYandex__3TSOI')
    


    @staticmethod
    def faq_number(number):
        return By.CSS_SELECTOR, f"#accordion__heading-{number}" 


    @staticmethod
    def answer_number(number):
        return By.CSS_SELECTOR, f"#accordion__panel-{number}"