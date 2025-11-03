from locators.main_page_locators import AccordionLocators, ButtonsLocators
from locators.order_page_locators import RentDataFormLocators

class AccordionsData:
    heading_base = AccordionLocators.ACCORDION_HEADING_BASE
    panel_base = AccordionLocators.ACCORDION_PANEL_BASE
    num_and_panel_text = [
        {'num': 0,
         'text': 'Сутки — 400 рублей. Оплата курьеру — наличными или картой.'},
        {'num': 1,
         'text': 'Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать '
                 'несколько заказов — один за другим.'
         },
        {'num': 2,
         'text': 'Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени '
                 'аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, '
                 'суточная аренда закончится 9 мая в 20:30.'
         },
        {'num': 3,
         'text': 'Только начиная с завтрашнего дня. Но скоро станем расторопнее.'
         },
        {'num': 4,
         'text': 'Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.'
         },
        {'num': 5,
         'text': 'Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься '
                 'без передышек и во сне. Зарядка не понадобится.'
         },
        {'num': 6,
         'text': 'Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.'
         },
        {'num': 7,
         'text': 'Да, обязательно. Всем самокатов! И Москве, и Московской области.'
         }
    ]


class OrderPassData:
    order_pass_data = [
        {
            'button': ButtonsLocators.HEADER_ORDER_BUTTON,
            'first_name': 'Иван',
            'last_name': 'Петров',
            'address': 'Балчуг, 7',
            'metro': 0,
            'phone': '+790912345678',
            'date': '31.12.2025',
            'rent_period': 0,
            'color': RentDataFormLocators.COLOR_CHECKBOX_BLACK,
            'comment': 'Оставьте на видном месте'
        },
        {
            'button': ButtonsLocators.ROADMAP_ORDER_BUTTON,
            'first_name': 'Петр',
            'last_name': 'Иванов',
            'address': 'Москва, Кремль',
            'metro': 5,
            'phone': '+79091234567',
            'date': '01.01.2026',
            'rent_period': 1,
            'color': RentDataFormLocators.COLOR_CHECKBOX_GREY,
            'comment': 'Пришлите фото, где оставили'
        }
    ]