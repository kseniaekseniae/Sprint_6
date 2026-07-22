import pytest
from data import ANSWERS_DATA
from pages.home_page import HomePage
import allure


@allure.feature('Раздел "Вопросы о важном"')
class TestFaqSection:


    @allure.title("Проверка открытия текста ответа на вопрос")
    @allure.description("При клике на вопрос должен открываться соответствующий текст")
    @pytest.mark.parametrize("number, answer", 
    [(0, ANSWERS_DATA[0]),
     (1, ANSWERS_DATA[1]),
     (2, ANSWERS_DATA[2]),
     (3, ANSWERS_DATA[3]),
     (4, ANSWERS_DATA[4]),
     (5, ANSWERS_DATA[5]),
     (6, ANSWERS_DATA[6]),
     (7, ANSWERS_DATA[7]),])
    def test_click_to_price_question(self, driver, number, answer):
        home_page = HomePage(driver)
        home_page.open()
        home_page.click_to_accept_coookie()
        home_page.click_on_question(number)

        assert home_page.get_answer_text(number) == answer
        