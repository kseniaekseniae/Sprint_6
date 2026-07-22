from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage
import allure


class OrderPage(BasePage):


    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Кликаем на логотип Самоката")
    def click_on_scooter_logo(self):
        from pages.home_page import HomePage
        self.click_on_element(OrderPageLocators.SCOOTER_LOGO)
        return HomePage(self.driver)
    
    @allure.step("Кликаем на логотип Яндекса")
    def click_on_yandex_logo(self):
        self.click_on_element(OrderPageLocators.YANDEX_LOGO)
    
    @allure.step("Заполняем поле 'Имя' значением: {name}")
    def fill_name(self, name):
        self.send_keys(OrderPageLocators.NAME_FIELD, name) 

    @allure.step("Заполняем поле 'Фамилия' значением: {last_name}")
    def fill_last_name(self, last_name):
        self.send_keys(OrderPageLocators.LAST_NAME_FIELD, last_name)

    @allure.step("Заполняем поле 'Адрес' значением: {adress}")
    def fill_adress(self, adress):
        self.send_keys(OrderPageLocators.ADRESS_FIELD, adress)

    @allure.step("Выбираем в списке станцию для поля 'Станция метро': {station}")
    def choose_subway_station(self, station):
        self.click_on_element(OrderPageLocators.SUBWAY_STATION_FIELD)
        specific_station = self._make_specific_station_locator(station)
        self.click_on_element(specific_station)
           
    @allure.step("Выбираем в календаре день для поля 'Когда привезти самокат': {day}")
    def choose_delivery_day(self, day):
        self.click_on_element(OrderPageLocators.DELIVERY_DATE_FIELD)
        specific_day = self._make_specific_day_locator(day)
        self.click_on_element(specific_day)

    @allure.step("Выбираем в списке срок для поля 'Срок аренды': {period}")
    def choose_rental_period(self, period):
        self.click_on_element(OrderPageLocators.RENTAL_PERIOD_FIELD)
        specific_period = self._make_specific_period_locator(period)
        self.click_on_element(specific_period)

    @allure.step("Заполняем поле 'Телефон' значением: {phone_number}")
    def fill_phone_number(self, phone_number):
        self.send_keys(OrderPageLocators.PHONE_NUMBER_FIELD, phone_number)

    @allure.step("Продолжаем оформление заказа после заполнения первой части формы (кнопка 'Далее')")
    def click_next_button(self):
        self.click_on_element(OrderPageLocators.FORM_NEXT_BUTTON)
    
    @allure.step("Выбираем цвет самоката")
    def choose_scooter_color(self, locator):
        self.click_on_element(locator)
    
    @allure.step("Заполняем поле 'Комментарий' значением: {comment}")
    def fill_comment(self, comment):
        self.send_keys(OrderPageLocators.COMMENT_FIELD, comment)   
                
    @allure.step("Оформляем заказ (кнопка 'Заказать')")            
    def make_order(self):
        self.click_on_element(OrderPageLocators.FORM_ORDER_BUTTON) 

    @allure.step("Подтверждаем заказ (кнопка 'Да')")
    def confirm_order(self):
        self.click_on_element(OrderPageLocators.FORM_CONFIRM_ORDER_BUTTON)   

    @allure.step("Проверяем информацию о заказе на попапе")
    def check_popup_info(self):
        return self.get_text_from_element(OrderPageLocators.ORDER_POPUP)

    @allure.step("Получаем точный локатор для выбора в поле 'Станция метро' по значению: {station}")
    def _make_specific_station_locator(self, station):
        return (OrderPageLocators.STATION[0], OrderPageLocators.STATION[1].format(station))
    
    @allure.step("Получаем точный локатор для выбора в поле 'Когда привезти самокат' по значению: {day}")
    def _make_specific_day_locator(self, day):
        return (OrderPageLocators.DAY[0], OrderPageLocators.DAY[1].format(day))
    
    @allure.step("Получаем точный локатор для выбора в поле 'Срок аренды' по значению: {period}")
    def _make_specific_period_locator(self, period):
        return (OrderPageLocators.PERIOD[0], OrderPageLocators.PERIOD[1].format(period))
                    