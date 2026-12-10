from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import StaleElementReferenceException
from data import TEST_PASSWORD
from locators import LOGIN_BUTTON, LOGIN_SUBMIT_BUTTON,EMAIL_INPUT,PASSWORD_INPUT,USERNAME,USERAVATAR,NO_ACCOUNT_BUTTON,CONFIRM_PASSWORD_INPUT,SUBMIT_BUTTON,LOGOUT_BUTTON
class TestLogin:
    def test_successful_login(self,driver,random_email):

        driver.find_element(*LOGIN_BUTTON).click()
        WebDriverWait(driver, 5,).until(expected_conditions.element_to_be_clickable(NO_ACCOUNT_BUTTON)).click()

        WebDriverWait(driver, 5,ignored_exceptions=[StaleElementReferenceException]).until(expected_conditions.visibility_of_element_located(EMAIL_INPUT)).send_keys(random_email)
        driver.find_element(*PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        driver.find_element(*CONFIRM_PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        WebDriverWait(driver,5).until(expected_conditions.element_to_be_clickable(SUBMIT_BUTTON)).click()

        WebDriverWait(driver,5).until(expected_conditions.visibility_of_element_located(USERNAME))

        driver.find_element(*LOGOUT_BUTTON).click()

        WebDriverWait(driver,5).until(expected_conditions.visibility_of_element_located(LOGIN_BUTTON))
        driver.find_element(*LOGIN_BUTTON).click()
        
        WebDriverWait(driver, 5,ignored_exceptions=[StaleElementReferenceException]).until(expected_conditions.visibility_of_element_located(EMAIL_INPUT)).send_keys(random_email)
        driver.find_element(*PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        WebDriverWait(driver,5).until(expected_conditions.element_to_be_clickable(LOGIN_SUBMIT_BUTTON)).click()

        WebDriverWait(driver,5).until(expected_conditions.visibility_of_element_located(USERNAME))

        assert driver.current_url == 'https://qa-desk.education-services.ru/login'
        assert driver.find_element(*USERNAME).text == 'User.'
        assert driver.find_element(*USERAVATAR).is_displayed()