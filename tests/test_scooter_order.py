import pytest
from locators.order_page_locators import OrderPageLocators
from locators.home_page_locators import HomePageLocators
from pages.home_page import HomePage
import allure

@allure.feature("Заказ самоката")
class TestScooterOrder:


    @allure.title("Позитивный сценарий заказа самоката")
    @allure.description("Проверка полного флоу заказа с двумя наборами данных")
    @pytest.mark.parametrize("order_button, name, last_name, adress, station, phone_number, day, period, color, comment", 
    [(HomePageLocators.ORDER_BUTTON_LOWER, 'Ольга', 'Свирцева', 'г. Москва, ул. Фестивальная, д. 7', 'Митино', '89888888888', 21, 'сутки', OrderPageLocators.BLACK_COLOR_CHECKBOX, 'Очень жду!'), 
     (HomePageLocators.ORDER_BUTTON_UPPER, 'Олег', 'Свирцев', '', 'Речной вокзал', '79777777777', '30', 'двое суток', OrderPageLocators.GREY_COLOR_CHECKBOX, '')])
    def test_order_scooter(self, driver, order_button, name, last_name, adress, station, phone_number, day, period, color, comment):
        home_page = HomePage(driver)
        home_page.open()
        home_page.click_to_accept_coookie()
        order_page = home_page.click_on_order_button(order_button)
        order_page.fill_name(name)
        order_page.fill_last_name(last_name)
        order_page.fill_adress(adress)
        order_page.choose_subway_station(station)
        order_page.fill_phone_number(phone_number)
        order_page.click_next_button()
        order_page.choose_delivery_day(day)
        order_page.choose_rental_period(period)
        order_page.choose_scooter_color(color)
        order_page.fill_comment(comment)
        order_page.make_order()
        order_page.confirm_order()

        assert 'Заказ оформлен' in order_page.check_popup_info()
