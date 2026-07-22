from selenium.webdriver.common.by import By


class HomePageLocators:

    # Кнопка принятия куки
    COOKIE_BUTTON = (By.CLASS_NAME, 'App_CookieButton__3cvqF')

    # Раздел "Вопросы о важном"
    QUESTION_OF_FAQ_SECTION = (By.ID, 'accordion__heading-{}')
    ANSWER_OF_FAQ_SECTION = (By.ID, 'accordion__panel-{}')

    # Верхняя и нижняя кнопки "Заказать"
    ORDER_BUTTON_UPPER = (By.XPATH, "//div[@class='Header_Nav__AGCXC']/button[text()='Заказать']")
    ORDER_BUTTON_LOWER = (By.XPATH, "//div[@class='Home_RoadMap__2tal_']//button[text()='Заказать']")
    