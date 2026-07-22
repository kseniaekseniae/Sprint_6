from locators.home_page_locators import HomePageLocators
from pages.base_page import BasePage
import allure
import url


class HomePage(BasePage):

    URL = url.URL


    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Кликаем на вопрос по номеру: {number}")
    def click_on_question(self, number):
        question_locator = (HomePageLocators.QUESTION_OF_FAQ_SECTION[0], HomePageLocators.QUESTION_OF_FAQ_SECTION[1].format(number))
        self.click_on_element(question_locator)    
    
    @allure.step("Получаем ответ на вопрос по номеру: {number}")
    def get_answer_text(self, number):
        answer_locator = (HomePageLocators.ANSWER_OF_FAQ_SECTION[0], HomePageLocators.ANSWER_OF_FAQ_SECTION[1].format(number))
        return self.get_text_from_element(answer_locator)
    
    @allure.step("Кликаем на кнопку 'Заказать'")
    def click_on_order_button(self, locator): 
        from pages.order_page import OrderPage
        self.click_on_element(locator)
        return OrderPage(self.driver)
     
    @allure.step("Кликаем на верхнюю кнопку 'Заказать'") 
    def click_on_upper_order_button(self): 
        from pages.order_page import OrderPage
        self.click_on_element(HomePageLocators.ORDER_BUTTON_UPPER)
        return OrderPage(self.driver)
    
    @allure.step("Кликаем на нижнюю кнопку 'Заказать'")
    def click_on_lower_order_button(self):
        from pages.order_page import OrderPage
        self.click_on_element(HomePageLocators.ORDER_BUTTON_LOWER)
        return OrderPage(self.driver)
    
    @allure.step("Кликаем на кнопку принятия куки")
    def click_to_accept_coookie(self):
        self.click_on_element(HomePageLocators.COOKIE_BUTTON)
