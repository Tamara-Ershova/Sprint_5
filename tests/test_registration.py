from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import StaleElementReferenceException
from data import TEST_PASSWORD
from locators import LOGIN_BUTTON, NO_ACCOUNT_BUTTON,EMAIL_INPUT,PASSWORD_INPUT,CONFIRM_PASSWORD_INPUT,SUBMIT_BUTTON,USERNAME,USERAVATAR,EMAIL_INPUT_WRAPPER,PASSWORD_INPUT_WRAPPER ,CONFIRM_PASSWORD_INPUT_WRAPPER,EMAIL_ERROR_MESSAGE,LOGOUT_BUTTON

class TestRegistration:
    def test_successful_registration(self,driver,random_email):
        driver.find_element(*LOGIN_BUTTON).click()
        WebDriverWait(driver, 5,).until(expected_conditions.element_to_be_clickable(NO_ACCOUNT_BUTTON)).click()

        WebDriverWait(driver, 5,ignored_exceptions=[StaleElementReferenceException]).until(expected_conditions.visibility_of_element_located(EMAIL_INPUT)).send_keys(random_email)
        driver.find_element(*PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        driver.find_element(*CONFIRM_PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        WebDriverWait(driver,5).until(expected_conditions.element_to_be_clickable(SUBMIT_BUTTON)).click()

        WebDriverWait(driver,5).until(expected_conditions.visibility_of_element_located(USERNAME))

        assert driver.current_url == 'https://qa-desk.education-services.ru/regiatration'
        assert driver.find_element(*USERNAME).text == 'User.'
        assert driver.find_element(*USERAVATAR).is_displayed()


    def test_registration_invalid_email_format_fails(self,driver):
        
        driver.find_element(*LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(NO_ACCOUNT_BUTTON)).click()
        
        invalid_email = "tamara@tamara.com"
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(EMAIL_INPUT)).send_keys(invalid_email)
        driver.find_element(*PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        driver.find_element(*CONFIRM_PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        driver.find_element(*SUBMIT_BUTTON).click()

        assert "input_inputError" in driver.find_element(*EMAIL_INPUT_WRAPPER).get_attribute("class")
        assert "input_inputError" in driver.find_element(*PASSWORD_INPUT_WRAPPER).get_attribute("class")
        assert "input_inputError" in driver.find_element(*CONFIRM_PASSWORD_INPUT_WRAPPER).get_attribute("class")

        error_message = driver.find.element(*EMAIL_ERROR_MESSAGE)
        assert error_message.is_displayed() and error_message.text == 'Ошибка'

    def test_registration_existing_user(self, driver, random_email):

        driver.find_element(*LOGIN_BUTTON).click()
        WebDriverWait(driver, 5,).until(expected_conditions.element_to_be_clickable(NO_ACCOUNT_BUTTON)).click()

        WebDriverWait(driver, 5,ignored_exceptions=[StaleElementReferenceException]).until(expected_conditions.visibility_of_element_located(EMAIL_INPUT)).send_keys(random_email)
        driver.find_element(*PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        driver.find_element(*CONFIRM_PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        WebDriverWait(driver,5).until(expected_conditions.element_to_be_clickable(SUBMIT_BUTTON)).click()

        WebDriverWait(driver,5).until(expected_conditions.visibility_of_element_located(USERNAME))

        driver.find_element(*LOGOUT_BUTTON).click()

        WebDriverWait(driver,5).until(expected_conditions.element_to_be_clickable(LOGIN_BUTTON)).click()
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(NO_ACCOUNT_BUTTON)).click()

        WebDriverWait(driver, 5,ignored_exceptions=[StaleElementReferenceException]).until(expected_conditions.visibility_of_element_located(EMAIL_INPUT)).send_keys(random_email)
        driver.find_element(*PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        driver.find_element(*CONFIRM_PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        WebDriverWait(driver,5).until(expected_conditions.element_to_be_clickable(SUBMIT_BUTTON)).click()

        WebDriverWait(driver,5).until(expected_conditions.text_to_be_present_in_element_attribute(EMAIL_INPUT_WRAPPER,"class","input_inputError"))
        assert "input_inputError" in driver.find_element(*EMAIL_INPUT_WRAPPER).get_attribute("class")
        assert "input_inputError" in driver.find_element(*PASSWORD_INPUT_WRAPPER).get_attribute("class")
        assert "input_inputError" in driver.find_element(*CONFIRM_PASSWORD_INPUT_WRAPPER).get_attribute("class")

        error_message = driver.find_element(*EMAIL_ERROR_MESSAGE)
        assert error_message.is_displayed() and error_message.text == 'Ошибка'



