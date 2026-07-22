from pages.home_page import HomePage
import allure

@allure.feature("Переходы по логотипам")
class TestTransitions:


    @allure.title("Переход по логотипу Самоката")
    @allure.description("Проверка перехода на главную страницу по клику на логотип Самоката")
    def test_transition_to_home_page(self, driver):
        home_page = HomePage(driver)
        home_page.open()
        home_page.click_to_accept_coookie()
        order_page = home_page.click_on_upper_order_button()
        home_page = order_page.click_on_scooter_logo()
        
        assert home_page.get_url() == HomePage.URL

        
    @allure.title("Переход по логотипу Яндекса")
    @allure.description("Проверка перехода на Дзен с открытием новой страницы по клику на логотип Яндекса")
    def test_transition_with_redirection_to_new_page(self, driver):
        home_page = HomePage(driver)
        home_page.open()
        home_page.click_to_accept_coookie()
        order_page = home_page.click_on_lower_order_button()
        order_page.click_on_yandex_logo()
        order_page.switch_to_new_window()
        order_page.wait_url_contains('dzen.ru')
        
        assert 'dzen.ru' in order_page.get_url()
        