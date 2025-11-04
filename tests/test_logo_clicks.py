import allure

from pages.dzen_page import DzenPage
from urls import PageUrls
from pages.main_page import MainPage
from pages.order_page import OrderPage

class TestLogoClicks:

    @allure.title('Проверка клика по логотипу Самоката')
    @allure.description('Переходим на страницу заказа, кликаем по логотипу Самоката, ожидаем переход на главную')
    def test_scooter_logo_click(self, driver):
        order_page = OrderPage(driver)
        main_page = MainPage(driver)

        order_page.go_to_url(PageUrls.ORDER_PAGE_URL)
        order_page.click_scooter_logo()
        main_page.close_cookie_consent()

        assert main_page.check_main_page_loaded(), 'Страница Самоката не загрузилась'

    @allure.title('Проверка клика по логотипу Яндекса')
    @allure.description('Переходим на страницу заказа, кликаем по логотипу Яндекса, ожидаем переход на главную Дзена')
    def test_yandex_logo_click(self, driver):
        order_page = OrderPage(driver)
        dzen_page = DzenPage(driver)

        order_page.go_to_url(PageUrls.ORDER_PAGE_URL)
        order_page.click_yandex_logo()
        order_page.go_to_next_tab()
        assert dzen_page.check_dzen_page_loaded(), 'Страница Дзен не загрузилась'