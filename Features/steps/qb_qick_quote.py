""""
Quote and Buy Quick Quote Flow 

"""

import time
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
import selenium.webdriver.support.expected_conditions as ec
from utilities import *


class QuickQuote:

    def __init__(self, driver):
        self.driver = driver
        self.script = """
            const chatbox = document.getElementsByClassName('crisp-client')[0];
            chatbox.style.display = 'none';
        """
        self.user = load_user_info(user_data="user-data\qb_user.json")


def get_quote(self):

    #Setup
    next_xpath = "//footer/div/button"
    get_started_url = "https://uat-v2-quote-and-buy.azurewebsites.net/quote-and-buy/get-started"
    
    self.driver.get(get_started_url)
    lead_option = WebDriverWait(self.driver, timeout=20).until(ec.presence_of_element_located((By.ID, 'option1')))
    lead_option.click()

    #startnow
    start_now =self.driver.find_element(By.XPATH, "/html/body/div[14]/div/div/div[2]/button[2]")
    start_now.click()

    #individual
    user_type = WebDriverWait(self.driver, timeout=30).until(ec.presence_of_element_located((By.XPATH, "//*[@id='user-type-section']/div/div[2]/div[1]/div")))
    user_type.click()

    trn = WebDriverWait(self.driver, timeout=30).until(ec.element_to_be_clickable((By.ID, 'TRN')))
    trn.send_keys(self.user['trn'])

    agreement = WebDriverWait(self.driver, timeout=20).until(ec.element_to_be_clickable((By.ID, 'GetStartedTermsAndConditionsI Agree')))
    agreement.click()

    dob = WebDriverWait(self.driver, timeout=30).until(ec.element_to_be_clickable((By.ID, 'DOB')))
    dob.send_keys(self.user['dob'])

    #next button
    self.driver.find_element(By.XPATH, next_xpath).click()

    self.driver.execute_script(self.script)
    #About you yes

    confirm_user = WebDriverWait(self, timeout=30).until(ec.element_to_be_clickable((By.XPATH, "//*[@id='InsuredConfirmation-question']/div/button[2]")))
    confirm_user.click()

    #Start happy path
    wait_click(self.driver, "//*[@id='haveChassisNumber-question']/div[2]/button[2]")

    plateno = WebDriverWait(self.driver, timeout=20).until(ec.element_to_be_clickable((By.XPATH, "//div[@id='plateNo']/input[1]")))
    plateno.send_keys(self.user['reg no'])

    #Ok button
    wait_click(self.driver, "//*[@id='undefined']/div[1]/div[3]/button")

    #confirm vehicle
    wait_click(self.driver, "//*[@id='undefined']/div/div/div[3]/div[2]")

    #Seats
    wait_click(self.driver, "//*[@id='NumberOfSeats']/div")
    wait_click(self.driver, "//*[text()='5 seats']")

    #Powered By
    wait_click(self.driver, "//*[@id='undefined']/div[1]/div[2]/div[2]/div")

    #cc rating
    cc_rating = WebDriverWait(self.driver, timeout=20).until(ec.element_to_be_clickable((By.ID, "EngineCapacity")))
    cc_rating.send_keys('5000')

    #ok for cc rating
    wait_click(self.driver, "//*[@id='undefined']/div/div[2]/button")

    #Selecting RH drive 
    wait_click(self.driver, "/html/body/div[1]/div/div[2]/div[2]/div/form/div[2]/div[8]/div/div/div[2]/div[2]/div")

    #No loan
    wait_click(self.driver, "/html/body/div[1]/div/div[2]/div[2]/div/form/div[2]/div[10]/div/div[1]/div/div[2]/button[1]")

    #Vehicle Value
    v_value = WebDriverWait(self.driver, timeout=30).until(ec.element_to_be_clickable((By.ID, '8')))
    v_value.send_keys(self.user['veh value'])

    #ok
    wait_click(self.driver, "/html/body/div[1]/div/div[2]/div[2]/div/form/div[2]/div[11]/div/div/div[3]/button")

    #Click Social Domestic
    wait_click(self.driver, "/html/body/div[1]/div/div[2]/div[2]/div/form/div[2]/div[12]/div/div/div[2]/div[1]/div")
    wait_click(self.driver, xpath=next_xpath)

    #Driver Section
    #Yes to main drver
    wait_click(self.driver, "//*[@id='isDriver-question']/div[2]/button[2]")

    #Driver Coverage
    wait_click(self.driver, "/html/body/div[1]/div/div[2]/div[2]/div/form/div[2]/div[2]/div/div/div[2]/div[1]/div")
    #Confirm
    wait_click(self.driver, "/html/body/div[1]/div/div[2]/div[2]/div/form/div[2]/div[2]/div/div/div[3]/button")

    #Confirm Drivers
    wait_click(self.driver, "/html/body/div[1]/div/div[2]/div[2]/div/form/div[2]/div[3]/div[2]/div[2]/button")

    #Have a claim?
    wait_click(self.driver, "/html/body/div[1]/div/div[2]/div[2]/div/form/div[2]/div[4]/div/div[1]/div/div[2]/button[1]")
    wait_click(self.driver, next_xpath)

    #have ncd
    wait_click(self.driver, "/html/body/div[1]/div/div[2]/div[2]/div/form/div[2]/div[1]/div/div/div/div[2]/button[2]")
    wait_click(self.driver, "//*[@id='noClaimYear']/div")
    wait_click(self.driver, "//*[text()='5 years and over']")

    #claim denial
    wait_click(self.driver, "/html/body/div[1]/div/div[2]/div[2]/div/form/div[2]/div[3]/div/div/div/div[2]/button[1]")
    wait_click(self.driver, next_xpath)

    #Skip
    wait_click(self.driver, "/html/body/div[1]/div/div[2]/div[2]/div/form/div/div/div/div[2]/div[3]/a")

    success = WebDriverWait(self.driver, timeout=30).until(ec.visibility_of_element_located((By.ID, '0')))
    time.sleep(5)