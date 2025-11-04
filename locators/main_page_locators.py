from selenium.webdriver.common.by import By

class AccordionLocators:
    ACCORDION_HEADING_BASE = [By.ID, 'accordion__heading-{}'] #Шаблон для локатора вопроса в секции вопрос-ответ
    ACCORDION_PANEL_BASE = [By.ID, 'accordion__panel-{}'] #Шаблон для локатора ответа в секции вопрос-ответ

class ButtonsLocators:
    COOKIES_CONFIRM_BUTTON = [By.ID, 'rcc-confirm-button'] #Кнопка согласия с использованием cookies
    HEADER_ORDER_BUTTON = [By.XPATH, './/div[@class="Header_Nav__AGCXC"]/button[@class="Button_Button__ra12g"]']
                                                                                            #Кнопка "Заказать" в хэдере
    ROADMAP_ORDER_BUTTON = [By.XPATH, './/div[@class="Home_FinishButton__1_cWm"]/button']
                                                                        #Кнопка "Заказать" под последовательностью заказа

