import random 
import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get("https://qa-desk.education-services.ru/")

    yield driver

    driver.quit()

@pytest.fixture
def random_email():
    number = random.randint(1000, 99999)
    return f"tamara{number}@yandex.ru"
