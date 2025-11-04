from selenium.webdriver.common.by import By

class CustomerDataFormLocators:
    FIRST_NAME_INPUT = [By.XPATH, './/input[@placeholder="* Имя"]'] #Поле для ввода имени
    LAST_NAME_INPUT = [By.XPATH, './/input[@placeholder="* Фамилия"]'] #Поле для ввода фамилии
    ADDRESS_INPUT = [By.XPATH, './/input[@placeholder="* Адрес: куда привезти заказ"]'] #Поле для ввода адреса
    METRO_INPUT = [By.XPATH, './/input[@placeholder="* Станция метро"]'] #Поле для выбора станции метро
    METRO_DROPDOWN = [By.XPATH, './/div[@class="select-search__select"]'] #Выпадающий список станций
    METRO_STATIONS_BUTTONS_LIST = [By.CLASS_NAME, "select-search__option"] #Все станции в списке
    PHONE_INPUT = [By.XPATH, './/input[@placeholder="* Телефон: на него позвонит курьер"]'] #Поле для ввода телефона
    NEXT_BUTTON = [By.XPATH, './/div[@class="Order_NextButton__1_rCA"]/button'] #Кнопка "Далее"


class RentDataFormLocators:
    DATE_INPUT = [By.XPATH, './/input[@placeholder="* Когда привезти самокат"]'] #Поле для ввода даты
    RENT_PERIOD_OPEN_BUTTON = [By.XPATH, './/div[@class="Dropdown-control"]/div/span'] #Кнопка раскрытия списка периодов
    RENT_PERIOD_DROPDOWN = [By.CLASS_NAME, 'Dropdown-menu'] #Выпадающий список периодов аренды
    RENT_PERIOD_LIST = [By.XPATH, './/div[@class="Dropdown-menu"]/div'] #Все периоды аренды
    COLOR_CHECKBOX_BLACK = [By.ID, 'black'] #Чекбокс цвета самоката "Черный жемчуг"
    COLOR_CHECKBOX_GREY = [By.ID, 'grey'] #Чекбокс цвета самоката "Серая безысходность"
    COMMENT_INPUT = [By.XPATH, './/input[@placeholder="Комментарий для курьера"]'] #Поле для ввода комментария
    ORDER_BUTTON = [By.XPATH, './/*[contains(@class, "Button_Middle") and text()="Заказать"]'] #Кнопка "Заказать"
    CONFIRM_BUTTON = [By.XPATH, './/button[text()="Да"]'] #Кнопка "Да"
    CHECK_STATUS_BUTTON = [By.XPATH, './/button[text()="Посмотреть статус"]'] #Кнопка "Посмотреть статус"


class HeaderLogosLocators:
    SCOOTER_LOGO = [By.XPATH, './/a[@class="Header_LogoScooter__3lsAR"]'] #Логотип Самоката
    YANDEX_LOGO = [By.XPATH, './/a[@class="Header_LogoYandex__3TSOI"]'] #Логотип Яндекса