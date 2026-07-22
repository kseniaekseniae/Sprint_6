import pytest
from selenium import webdriver

# Создание экземпляра драйвера
@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()
    