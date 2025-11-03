import pytest
import allure

from helpers import format_locators
from pages.main_page import MainPage
from data import AccordionsData
from urls import PageUrls

class TestAccordionPanelsTexts:
    driver = None

    @allure.title('Проверка текстов секции Вопрос-Ответ')
    @allure.description('Разворачиваем вопросы в аккордеоне и сверяем тексты ответов с ожидаемыми')
    @pytest.mark.parametrize('data', AccordionsData.num_and_panel_text)
    def test_accordion_panels_texts(self, driver, data):
        driver.get(PageUrls.main_page_url)
        main_page = MainPage(driver)
        main_page.close_cookie_consent()

        heading = format_locators(AccordionsData.heading_base, data['num'])
        panel = format_locators(AccordionsData.panel_base, data['num'])
        main_page.scroll_to_element(heading)
        main_page.wait_and_click_element(heading)

        assert main_page.check_panel_text(panel=panel, text=data['text'])
