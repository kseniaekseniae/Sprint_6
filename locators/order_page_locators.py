from selenium.webdriver.common.by import By


class OrderPageLocators:

    # Поля: Имя, Фамилия, Адрес, Телефон, Комментарий
    NAME_FIELD = (By.XPATH, '//input[@placeholder="* Имя"]')
    LAST_NAME_FIELD = (By.XPATH, '//input[@placeholder="* Фамилия"]')
    ADRESS_FIELD = (By.XPATH, '//input[@placeholder="* Адрес: куда привезти заказ"]')
    PHONE_NUMBER_FIELD = (By.XPATH, '//input[@placeholder="* Телефон: на него позвонит курьер"]')
    COMMENT_FIELD = (By.XPATH, '//input[@placeholder="Комментарий для курьера"]')

    # Поле станции метро и самой станции в списке
    SUBWAY_STATION_FIELD = (By.XPATH, '//input[@placeholder="* Станция метро"]')
    STATION = (By.XPATH, '//div[contains(@class, "Order_Text__2broi") and text()="{}"]')

    # Поле выбора даты и сама дата в календаре
    DELIVERY_DATE_FIELD = (By.XPATH, '//input[@placeholder="* Когда привезти самокат"]')
    DAY = (By.XPATH, '//div[contains(@class, "react-datepicker__day") and text()="{}"]')

    # Поле срока аренды и строка с количеством дней в списке
    RENTAL_PERIOD_FIELD = (By.XPATH, '//div[@class="Dropdown-root"]')
    PERIOD = (By.XPATH, '//div[contains(@class, "Dropdown-option") and text()="{}"]')

    # Чекбоксы для выбора цвета
    BLACK_COLOR_CHECKBOX = (By.ID, 'black')
    GREY_COLOR_CHECKBOX = (By.ID, 'grey')

    # Кнопки "Далее", "Заказать", "Да"
    FORM_NEXT_BUTTON = (By.XPATH, '//button[text()="Далее"]')
    FORM_ORDER_BUTTON = (By.XPATH, "//div[@class='Order_Buttons__1xGrp']/button[text()='Заказать']")
    FORM_CONFIRM_ORDER_BUTTON = (By.XPATH, "//button[text()='Да']")

    # Попап о создании заказа
    ORDER_POPUP = (By.CLASS_NAME, 'Order_Modal__YZ-d3')

    # Логотипы скутера и Яндекса
    SCOOTER_LOGO = (By.CLASS_NAME, 'Header_LogoScooter__3lsAR')
    YANDEX_LOGO = (By.CLASS_NAME, 'Header_LogoYandex__3TSOI')
    