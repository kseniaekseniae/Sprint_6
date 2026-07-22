from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


class BasePage:


    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открываем страницу")
    def open(self):
        self.driver.get(self.URL) 

    @allure.step("Получаем URL страницы")
    def get_url(self):
        return self.driver.current_url

    @allure.step("Ожидаем видимость элемента: {locator}")
    def _wait_for_element_visible(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))

    @allure.step("Ожидаем кликабельность элемента: {locator}")
    def _wait_for_element_to_be_clickable(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))
    
    @allure.step("Кликаем по элементу: {locator}")
    def click_on_element(self, locator):
        self._wait_for_element_visible(locator)
        self._wait_for_element_to_be_clickable(locator).click() 
      
    @allure.step("Получаем текст из элемента: {locator}")  
    def get_text_from_element(self, locator):     
        return self._wait_for_element_visible(locator).text
    
    @allure.step("Вводим текст в поле данных: {locator}")
    def send_keys(self, locator, keys):
        element = self._wait_for_element_visible(locator)
        element.clear()
        element.send_keys(keys)

    @allure.step("Ожидаем, что адрес загружаемой страницы содержит в себе: {url}")
    def wait_url_contains(self, url):
        return WebDriverWait(self.driver, 10).until(EC.url_contains(url))
    
    @allure.step("Переходим в новое окно браузера")
    def switch_to_new_window(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])     
