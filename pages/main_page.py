import allure

from locators.main_page_locators import ButtonsLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Закрытие уведомления о Cookie')
    def close_cookie_consent(self):
        self.wait_and_click_element(ButtonsLocators.COOKIES_CONFIRM_BUTTON)

    @allure.step('Проверка соответствия текста ответа ожидаемому')
    def check_panel_text(self, panel, text):
        actual_text = self.wait_and_get_text_from_element(panel)
        return actual_text == text

    @allure.step('Проверка перехода на главную страницу')
    def check_main_page_loaded(self):
        scooter_pic = self.wait_and_get_element(ButtonsLocators.HEADER_ORDER_BUTTON)
        return scooter_pic

