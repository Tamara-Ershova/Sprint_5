from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import StaleElementReferenceException
from data import TEST_PASSWORD, AD_PRICE, AD_NAME, AD_DESCRIPTION
from locators import LOGIN_BUTTON,CREATE_AD_BUTTON,AUTH_MODAL_TITLE, LOGIN_SUBMIT_BUTTON,EMAIL_INPUT,PASSWORD_INPUT,AD_NAME_INPUT,CATEGORY_BOOKS,AD_CITY_INPUT,CITY_OPTION,AD_PRICE_INPUT,AD_APPLY_BUTTON,AD_CATEGORY_INPUT,AD_DESCRIPTION_INPUT,CITY_OPTION,ITEM_VALUE_RADIOBUTTON,USERAVATAR,LAST_AD_TITLE,USERNAME,NO_ACCOUNT_BUTTON,CONFIRM_PASSWORD_INPUT,SUBMIT_BUTTON,LOGOUT_BUTTON
class TestLogin:
    def test_post_ad_unauthorized_user(self,driver):
        driver.find_element(*CREATE_AD_BUTTON).click()

        WebDriverWait(driver,(5)).until(expected_conditions.visibility_of_element_located(AUTH_MODAL_TITLE))

        assert driver.find_element(*AUTH_MODAL_TITLE).is_displayed
        assert driver.find_element(*AUTH_MODAL_TITLE).text == "Чтобы разместить объявление, авторизуйтесь"

    def test_post_ad_authorized_user(self,driver,random_email):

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
    
        WebDriverWait(driver,5).until(expected_conditions.element_to_be_clickable(CREATE_AD_BUTTON)).click()

        driver.find_element(*AD_NAME_INPUT).send_keys(AD_NAME)
        driver.find_element(*AD_CATEGORY_INPUT).click()
        WebDriverWait(driver,5).until(expected_conditions.element_to_be_clickable(CATEGORY_BOOKS)).click

        driver.find_element(*ITEM_VALUE_RADIOBUTTON).click()

        driver.find_element(*AD_CITY_INPUT).click()
        WebDriverWait(driver,5).until(expected_conditions.element_to_be_clickable(CITY_OPTION)).click

        driver.find_element(*AD_DESCRIPTION_INPUT).send_keys(AD_DESCRIPTION)
       

        driver.find_element(*AD_PRICE_INPUT).send_keys(AD_PRICE)
        driver.find_element(*AD_APPLY_BUTTON).click()

        WebDriverWait(driver, (5)).until(expected_conditions.element_to_be_clickable(USERAVATAR)).click()
        last_ad_title = WebDriverWait(driver,(5)).until(expected_conditions.visibility_of_element_located(LAST_AD_TITLE))

        assert last_ad_title.text == AD_NAME
        
