import allure

from locators.dzen_page_locators import DzenPageElementsLocators
from pages.base_page import BasePage


class DzenPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Проверка загрузки главной страницы Дзена')
    def check_dzen_page_loaded(self):
        dzen_pic = self.wait_and_get_element(DzenPageElementsLocators.DZEN_LOGO)
        return dzen_pic