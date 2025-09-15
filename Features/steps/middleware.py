""" this program is outline to test the functionality of the middleware servers for produciton and uat"""


from utilities import *


middleware_url = {
    "UAT": " https://agihqwdmw.advantagegeneral.com:8090/",
    "PROD": "https://wringer.advantagegeneral.com:8090"
}

def api_login():
    header = {
    'X-api-key': 'b336adcb-ab3d-4969-98ff-e3cca08bfbe7'
    }

    api_url = "https://advantagegeneral.com:8077/api/globalNameSearch"
    query = {
        'trn': '122250877',
        'dob': '21071998',
        'gender': 'Male',
        'is_a_company' : False,
        'company_name': '',
        'national_id_type': 'TRN'
    }

    response = requests.get(api_url, params=query, headers=header)
    print(response)


class Test_Middleware:

    def __init__(self, driver):
        self.driver = driver
        self.user = load_user_info(user_data=r"C:\Users\Morrisons\Documents\AGIC_Innovations\Scripts\Tester\user-data\user.json")


    def login(self):

        trn = wait(self.driver, xpath="//*[@id='root']/div/section/div/div[2]/div/form/div[2]/div[1]/label/input")
        trn.click()
        trn.send_keys(self.user['trn'])

        month_f = wait(self.driver, xpath="//*[@id='root']/div/section/div/div[2]/div/form/div[2]/div[2]/div/div[2]/label/div/div")
        month_f.click()
        month = self.driver.find_element(By.XPATH, f"//*[text()='{self.user['month']}']")
        month.click()

        day_f = wait(self.driver, xpath="//*[@id='root']/div/section/div/div[2]/div/form/div[2]/div[2]/div/div[3]/label/div/div")
        day_f.click()
        day = self.driver.find_element(By.XPATH, f"//*[text()='{self.user['day']}']")
        day.click()

        year_f = wait(self.driver, xpath="//*[@id='root']/div/section/div/div[2]/div/form/div[2]/div[2]/div/div[4]/label/div/div")
        year_f.click()
        year = self.driver.find_element(By.XPATH, f"//*[text()='{self.user['year']}']")
        year.click()

        gender_f = self.driver.find_element(By.XPATH, "//*[@id='root']/div/section/div/div[2]/div/form/div[2]/div[3]/label/div[2]/div")
        gender_f.click()
        gender = self.driver.find_element(By.XPATH, f"//*[text()='{self.user['gender']}']")
        gender.click()

        get_started = self.driver.find_element(By.XPATH, "//*[@id='root']/div/section/div/div[2]/div/form/div[2]/div[4]/div/button")
        get_started.click()

        WebDriverWait(self.driver, timeout=15).until(ec.visibility_of_element_located((By.XPATH, "//*[@id='root']/div/section/div/div/section/div/div/div[1]/div[1]/img")))
        print("Login Successful")
        
def test_middleware():
    script = """
            const chatbox = document.getElementsByClassName('crisp-client')[0];
            chatbox.style.display = 'none';
            """
    middleware_url = {
    "UAT": " https://agihqwdmw.advantagegeneral.com:8090/",
    "PROD": "https://wringer.advantagegeneral.com:8090"
    }
    d = driver_setup()
    test = Test_Middleware(d)

    d.get(middleware_url['UAT'])
    time.sleep(3)
    d.save_screenshot("./images/middleware-uat-state.png")
    d.get(middleware_url['PROD'])
    time.sleep(3)
    d.save_screenshot("./images/middleware-prod-state.png")
    print("Test Successfull")
    d.get('https://www.advantagegeneral.com/renewal/login')
    WebDriverWait(d, timeout=15).until(ec.presence_of_element_located((By.CLASS_NAME, 'crisp-client')))
    d.execute_script(script)
    test.login()
    time.sleep(3)
    d.save_screenshot("./images/login-prod.png")
    d.get("https://uat.advantagegeneral.com/renewal/login")
    WebDriverWait(d, timeout=15).until(ec.presence_of_element_located((By.CLASS_NAME, 'crisp-client')))
    d.execute_script(script)
    test.login()
    time.sleep(3)
    d.save_screenshot("./images/login-otp-uat.png")
    d.quit()



    