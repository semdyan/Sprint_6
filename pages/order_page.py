import allure

from selenium.webdriver.support import expected_conditions
from locators.order_page_locators import CustomerDataFormLocators, RentDataFormLocators, HeaderLogosLocators
from pages.base_page import BasePage


class OrderPage(BasePage):

    @allure.step('Переход к странице с заполнением данных пользователя')
    def open_order_page(self, button):
        self.scroll_to_element(button)
        self.wait_and_click_element(button)
        self.wait_and_get_element(CustomerDataFormLocators.PHONE_INPUT)

    @allure.step('Заполнение данных пользователя')
    def fill_customer_data_form(self, data):
        self.set_field(CustomerDataFormLocators.FIRST_NAME_INPUT, data['first_name'])
        self.set_field(CustomerDataFormLocators.LAST_NAME_INPUT, data['last_name'])
        self.set_field(CustomerDataFormLocators.ADDRESS_INPUT, data['address'])
        self.wait_and_click_element(CustomerDataFormLocators.METRO_INPUT)
        self.wait.until(expected_conditions.visibility_of_element_located(CustomerDataFormLocators.METRO_DROPDOWN))
        metro_stations = self.driver.find_elements(*CustomerDataFormLocators.METRO_STATIONS_BUTTONS_LIST)
        if len(metro_stations) > data['metro']:
            metro_stations[data['metro']].click()
        else:
            raise IndexError(
                f"Слишком большой номер станции метро: {data['metro']}. Максимальный номер: {len(metro_stations)}")
        self.wait.until(expected_conditions.invisibility_of_element_located(CustomerDataFormLocators.METRO_DROPDOWN))
        self.set_field(CustomerDataFormLocators.PHONE_INPUT, data['phone'])

    @allure.step('Заполнение данных заказа')
    def fill_order_data_form(self, data):
        self.set_field(RentDataFormLocators.DATE_INPUT, data['date'])
        self.wait_and_click_element(RentDataFormLocators.RENT_PERIOD_OPEN_BUTTON)
        self.wait.until(expected_conditions.visibility_of_element_located(RentDataFormLocators.RENT_PERIOD_DROPDOWN))
        rent_periods = self.driver.find_elements(*RentDataFormLocators.RENT_PERIOD_LIST)
        if len(rent_periods) > data['rent_period']:
            rent_periods[data['rent_period']].click()
        else:
            raise IndexError(
                f"Слишком большой номер периода аренды: {data['rent_period']}. Максимальный номер: {len(rent_periods)}")
        self.wait_and_click_element(data['color'])
        self.set_field(RentDataFormLocators.COMMENT_INPUT, data['comment'])

    @allure.step('Заполнение форм для заказа')
    def fill_order_happy_pass_forms(self, data):
        self.fill_customer_data_form(data)
        self.wait_and_click_element(CustomerDataFormLocators.NEXT_BUTTON)
        self.fill_order_data_form(data)
        self.wait_and_click_element(RentDataFormLocators.ORDER_BUTTON)
        self.wait_and_click_element(RentDataFormLocators.CONFIRM_BUTTON)

    @allure.step('Проверка модального окна подтверждающего заказ')
    def check_happy_pass(self, data):
        self.fill_order_happy_pass_forms(data)
        return self.wait_and_get_element(RentDataFormLocators.CHECK_STATUS_BUTTON)


    @allure.step('Клик по логотипу Самоката')
    def click_scooter_logo(self):
        self.wait_and_click_element(HeaderLogosLocators.SCOOTER_LOGO)

    @allure.step('Клик по логотипу Яндекса')
    def click_yandex_logo(self):
        self.wait_and_click_element(HeaderLogosLocators.YANDEX_LOGO)