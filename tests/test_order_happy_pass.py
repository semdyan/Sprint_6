import pytest
import allure

from urls import PageUrls
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import OrderPassData

class TestOrderHappyPass:

    @allure.title('Проверка happy-pass заказа')
    @allure.description('Переходим к форме заказа по обеим кнопкам "Заказать", заполняем формы, подтверждаем заказ')
    @pytest.mark.parametrize('data', OrderPassData.order_pass_data)
    def test_order_happy_pass(self, driver, data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.go_to_url(PageUrls.MAIN_PAGE_URL)
        main_page.close_cookie_consent()

        with allure.step('Проверка happy pass оформления заказа'):
            button = data['button']
            order_page.open_order_page(button)
            assert order_page.check_happy_pass(data)


