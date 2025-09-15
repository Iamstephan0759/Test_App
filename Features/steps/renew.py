""" This is the script for policy renewal"""

import time
import json
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import selenium.webdriver.support.expected_conditions as ec
from utilities import patch_report as pr
from middleware import test_middleware
from utilities import *






class Renewal:

    def __init__(self, driver):
        self.driver = driver
        self.user = load_user_info(user_data=r"C:\Users\Morrisons\Documents\AGIC_Innovations\Scripts\Tester\user-data\renewal-user.json")

    #routing to the home page and renewal landing page
    def setup(self, start_path="https://uat.advantagegeneral.com/"):
        self.driver.get(start_path)
        time.sleep(3)
        self.driver.get("https://uat.advantagegeneral.com/payments-landing")
        time.sleep(3)
        self.driver.get("https://uat.advantagegeneral.com/renewal/login")
        time.sleep(3)
        print("Setup complete")


    def login(self):
        
        chat_box_jscript = """
        const chatbox = document.getElementsByClassName('crisp-client')[0];
        chatbox.style.display = 'none';
        """

        self.driver.execute_script(chat_box_jscript)

        
        

        trn = wait(self.driver, xpath="//*[@id='root']/div/section/div/div[2]/div/form/div[2]/div[1]/label/input")
        trn.click()
        trn.send_keys(self.user['trn'])

        month_f = wait(self.driver, xpath="//*[@id='root']/div/section/div/div[2]/div/form/div[2]/div[2]/div/div[2]/label/div/div")
        month_f.click()
        month = wait(self.driver, xpath=f"//*[text()='{self.user['month']}']")
        month.click()

        day_f = wait(self.driver, xpath="//*[@id='root']/div/section/div/div[2]/div/form/div[2]/div[2]/div/div[3]/label/div/div")
        day_f.click()
        day = wait(self.driver, xpath=f"//*[text()='{self.user['day']}']")
        day.click()

        year_f = wait(self.driver, xpath="//*[@id='root']/div/section/div/div[2]/div/form/div[2]/div[2]/div/div[4]/label/div/div")
        year_f.click()
        year = wait(self.driver, xpath=f"//*[text()='{self.user['year']}']")
        year.click()

        gender_f = wait(self.driver, xpath="//*[@id='root']/div/section/div/div[2]/div/form/div[2]/div[3]/label/div[2]/div")
        gender_f.click()
        gender = wait(self.driver, xpath=f"//*[text()='{self.user['gender']}']")
        gender.click()

        get_started = wait(self.driver, xpath="//*[@id='root']/div/section/div/div[2]/div/form/div[2]/div[4]/div/button")
        get_started.click()

        WebDriverWait(self.driver, timeout=30).until(ec.visibility_of_element_located((By.XPATH, "//*[@id='root']/div/section/div/div/section/div/div/div[1]/div[1]/img")))
        print("Login Successful . . .")
        
    def otp(self):


        other_option = wait(self.driver, xpath="//*[@value='other']")
        other_option.click()

        pol_no = self.driver.find_element(By.XPATH, "//*[@id='root']/div/section/div/div/section/div/div/div[2]/form/div[1]/div[1]/label/input")
        pol_no.send_keys(self.user['policy no'])

        reg_no = self.driver.find_element(By.XPATH, "//*[@id='root']/div/section/div/div/section/div/div/div[2]/form/div[1]/div[2]/label/input")
        reg_no.send_keys(self.user['veh reg no'])


        submit = self.driver.find_element(By.XPATH, "//*[@id='root']/div/section/div/div/section/div/div/div[2]/form/div[3]/div/div/button")
        submit.click()
        print("User verified . . .")


    def kyc(self, cell="8762093412", email="MorrisonS@advantagegeneral.com"):
        phone = wait(self.driver, xpath="//*[@id='root']/div/section/div/div/div/form/div[1]/div[2]/div/div[2]/div[1]/input")
        phone.clear()
        phone.send_keys(cell)

        e_address = wait(self.driver, xpath="//*[@id='root']/div/section/div/div/div/form/div[1]/div[2]/div/div[3]/input")
        e_address.clear()
        #e_address.send_keys(email)

        cont = self.driver.find_element(By.XPATH, "//*[@id='root']/div/section/div/div/div/form/div[2]/button[2]")
        cont.click()
        print("User information updated . . ")


    def pol_sel(self):
        j_script = """
        const tooltp = document.getElementsByClassName('crisp-client')[0];
        tooltp.style.display = 'none';
        """
        
        click_js = """
            const submit_l = document.getElementsByClassName('swal2-confirm swal2-styled')[0];
            submit_l.click()
        """
        select_policy = wait(self.driver,xpath="//*[@id='root']/div/section/div/div/section/div[2]/div/div[3]/div[1]/div/div[2]/div/div/div[2]/div/div/button")
        time.sleep(1)
        select_policy.click()

        time.sleep(3)
        #submit_later = WebDriverWait(driver, timeout=10).until(ec.element_to_be_clickable((By.CLASS_NAME, "swal2-confirm swal2-styled")))
        #submit_later.click()
        self.driver.execute_script(click_js)

        # time.sleep(1)
        # driver.execute_script(""" 
        #                 const tooltp = document.getElementsByClassName('body-overlay')[0];
        #                     tooltp.style.display = 'none';
        #                     """)
        time.sleep(5)
        # driver.execute_script(j_script)
        # tooltip = wait(driver, xpath="//*[@id='root']/div/section/div/div/div/main/div/div/div[3]/div/div[1]/div[1]/div[2]/div[1]/div[2]/div[2]/svg")
        # if (tooltip):
        #     tooltip.click()
        contin = wait(self.driver, xpath="//*[@id='root']/div/section/div/div/div/main/div/div/div[3]/div/div[2]/button[2]")
        contin.click()
        print("Policy Selected")

    def add_ons(self):
        WebDriverWait(self.driver, timeout=30).until(ec.visibility_of_any_elements_located((By.XPATH, "//*[@id='root']/div/section/div/div/div/div[2]/div/div/div[2]/div[2]/div/div/div/div/div/div/div/div")))
        contin = self.driver.find_element(By.XPATH, "//*[@id='root']/div/section/div/div/div/div[2]/div/div/div[5]/button[2]")
        contin.click()
        print("Premium Calculations initiated . . .")

    def r_questions(self):
        questions = ["//*[@id='root']/div/section/div/div/section/div[2]/div/div[1]/div[2]/label[2]/input",
                    "//*[@id='root']/div/section/div/div/section/div[2]/div/div[2]/div[2]/label[2]/input",
                    "//*[@id='root']/div/section/div/div/section/div[2]/div/div[3]/div[2]/label[2]/input",
                    "//*[@id='root']/div/section/div/div/section/div[2]/div/div[4]/div[2]/label[2]/input",
                    "//*[@id='root']/div/section/div/div/section/div[2]/div/div[5]/div[2]/label[2]/input",
                    "//*[@id='root']/div/section/div/div/section/div[2]/div/div[6]/label/span"
                    ]
        
        header = wait(self.driver, xpath="//*[@id='root']/div/section/div/div/section/div[2]/div/h1")

        for q1 in questions:
            checkbox = self.driver.find_element(By.XPATH, q1)
            checkbox.click()

        contin = self.driver.find_element(By.XPATH, "//*[@id='root']/div/section/div/div/section/div[2]/div/div[7]/button[2]")
        contin.click()
        print("Renewal Questions answered . . .")

    def payment_sel(self):
        WebDriverWait(self.driver, timeout=30).until(ec.visibility_of_element_located((By.CLASS_NAME, "card-container")))
        full_payment = self.driver.find_element(By.XPATH, "//div[@class='card-container']/div[3]/span")
        full_payment.click()
        contin = self.driver.find_element(By.XPATH, "//*[@id='root']/div/section/div/div/section/div[2]/div/div[2]/button[2]")
        contin.click()
        i_agree = wait(self.driver, xpath="//*[@id='root']/div/section/div/div/section/div[2]/div/div/label/span")
        i_agree.click()
        submit = wait(self.driver, xpath="//*[@id='root']/div/section/div/div/section/div[2]/div/div/div[2]/button[2]")
        submit.click()
        print("Payment selected . . .")

    def payment_method(self):

        notice_submit_js = """
                        const submit = document.getElementsByClassName('swal2-confirm swal2-styled')[0];
                                submit.click();
                            """
        branch_selector = """
                        const branch = document.getElementsByClassName('react-select__control css-y8nywn-control')[0];
                            branch.click()


                            """

        pay_in_branch = wait(self.driver, xpath="//*[@id='root']/div/section/div/div/div/section/div[2]/div/div/div/div[2]/div[1]/div[1]/input")
        pay_in_branch.click()

        time.sleep(3)
        self.driver.execute_script(notice_submit_js)
        # submit_later = wait(driver ,xpath="/html/body/div[4]/div/div[6]/button[3]")
        # submit_later.click()

        time.sleep(2)
        select_branch = self.driver.find_element(By.XPATH, "//div[contains(@class, 'react-select-container css-2b097c-container')]")
        select_branch.click()

        branch = self.driver.find_element(By.XPATH, "//*[text()='New Kingston']")
        branch.click()

        contin = wait(self.driver, xpath="//*[@id='root']/div/section/div/div/div/section/div[2]/div/div[3]/div/button[2]")
        contin.click()
        print("Branch Selected")

        ext = wait(self.driver, xpath="/html/body/div[1]/div/section/div/div/div/div/div[3]/button")
        ext.click()
        print("Patch Renewal Test Complete \n PLease visit 4d Underwriter and take shots of the registry items")


def test_renewals():
    clean_report()
    d = driver_setup()
    test = Patch(d)
    test.setup()
    test.login()
    test.otp()
    test.kyc()
    test.pol_sel()
    test.add_ons()
    test.r_questions()
    test.payment_sel()
    test.payment_method()
    test_middleware()
    patch_report()
    middleware_report()
    d.quit()
    clean_img()
    



if __name__== '__main__':
    test_renewals()