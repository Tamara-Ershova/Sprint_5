from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import StaleElementReferenceException
from data import TEST_PASSWORD
from locators import LOGIN_BUTTON, CONFIRM_PASSWORD_INPUT,EMAIL_INPUT,PASSWORD_INPUT,USERNAME,LOGOUT_BUTTON,USERAVATAR,NO_ACCOUNT_BUTTON,SUBMIT_BUTTON
class TestLogout:
    def test_successful_logout(self,driver,random_email):
        driver.find_element(*LOGIN_BUTTON).click()
        WebDriverWait(driver, 5,).until(expected_conditions.element_to_be_clickable(NO_ACCOUNT_BUTTON)).click()

        WebDriverWait(driver, 5,ignored_exceptions=[StaleElementReferenceException]).until(expected_conditions.visibility_of_element_located(EMAIL_INPUT)).send_keys(random_email)
        driver.find_element(*PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        driver.find_element(*CONFIRM_PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        WebDriverWait(driver,5).until(expected_conditions.element_to_be_clickable(SUBMIT_BUTTON)).click()

        WebDriverWait(driver,5).until(expected_conditions.visibility_of_element_located(USERNAME))

        driver.find_element(*LOGOUT_BUTTON).click()

        WebDriverWait(driver,5).until(expected_conditions.visibility_of_element_located(LOGIN_BUTTON))

        login_button = driver.find_element(*LOGIN_BUTTON)
        assert login_button.is_displayed() and login_button.text == 'Вход и регистрация'
        assert WebDriverWait(driver, 5).until(expected_conditions.invisibility_of_element_located(USERAVATAR))
        assert WebDriverWait(driver, 5).until(expected_conditions.invisibility_of_element_located(USERNAME))