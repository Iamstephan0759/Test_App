""" This file will store all the utility functions"""

import os
import shutil
import requests
import time
import json
import docx
from docx.shared import Inches
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import selenium.webdriver.support.expected_conditions as ec
import pathlib
import csv

def load_user_info(user_data=""):
    with open(user_data, 'r') as temp:
        data = json.load(temp)
    return data

def driver_setup():
    s = Service(executable_path='chromedriver.exe')
    d = WebDriver(service=s)
    return d

def wait_click(driver, xpath, time=30):
    WebDriverWait(driver, timeout=time).until(ec.element_to_be_clickable((By.XPATH, xpath))).click()


def wait(driver, xpath, time=15):
    return WebDriverWait(driver, time).until(ec.element_to_be_clickable((By.XPATH, xpath)))

def clean_img(img_dir=r"C:\Users\Morrisons\Documents\AGIC_Innovations\Scripts\Tester\images"): 
    
    for image in os.listdir(img_dir):
        img_path = os.path.join(img_dir, image)
        if os.path.isfile(img_path):
            os.unlink(img_path)
    print("Image files removed")
    print("Cleaning complete . . .")

def clean_report(report_dir=r"C:\Users\Morrisons\Documents\AGIC_Innovations\Scripts\Tester\reports"):

    for report in os.listdir(report_dir):
        report_path = os.path.join(report_dir, report)
        if os.path.isfile(report_path):
            os.unlink(report_path)
    print("Report files  removed")



def middleware_report():
    new_report = docx.Document()
    new_report.add_heading("UAT MIDDLEWARE PATCH TEST RESULTS")
    new_report.add_paragraph("Screenshot 1: Server Running")
    new_report.add_picture('./images/middleware-uat-state.png', width=Inches(6.5), height=Inches(3.84))
    new_report.add_page_break()
    new_report.add_heading("Screenshot 2: Login successful and token generated ")
    new_report.add_picture('./images/login-otp-uat.png', width=Inches(6.5), height=Inches(3.84))
    new_report.save("./reports/Middleware-Report_test.docx")
    print("Middleware report generated successfully")

def patch_report():
    report = docx.Document()
    report.add_heading("PUBLIC WEBSITE POST-CHECK ACTIVITIES ")
    report.add_paragraph("Screenshot 1: The home page successfully loads. ")
    report.add_picture('./images/Home-page.png', width=Inches(6.5), height=Inches(3.84))
    report.add_page_break()
    report.add_paragraph("Screenshot 2: User selects “Renew Now” ")
    report.add_picture("./images/Renewal-landing-page.png", width=Inches(6.5), height=Inches(3.84))
    report.add_page_break()
    report.add_paragraph("Screenshot 3: User enters valid credentials.")
    report.add_picture('./images/login-portal.png', width=Inches(6.5), height=Inches(3.84))
    report.add_page_break()
    report.add_paragraph("Screenshot 4: The user selects a method to verify his identity. ")
    report.add_picture('./images/login-otp-uat.png', width=Inches(6.5), height=Inches(3.84))
    report.add_page_break()
    report.add_paragraph("Screenshot 5: The user’s identity is successfully verified and renewable policies are displayed.")
    report.add_picture('./images/Policy-Selection.png', width=Inches(6.5), height=Inches(3.84))
    report.add_page_break()
    report.add_paragraph("Screenshot 6: The available add-ons returned. ")
    report.add_picture('./images/Add-ons.png', width=Inches(6.5), height=Inches(3.84))
    report.add_page_break()
    report.add_paragraph("Screenshot 7: Payment plans calculation initiated. ")
    report.add_picture('./images/Calc-Premium.png', width=Inches(6.5), height=Inches(3.84))
    report.add_page_break()
    report.add_paragraph("Screenshot 8: Available payment plans returned with correct calculations. ")
    report.add_picture('./images/Payment-PLans.png', width=Inches(6.5), height=Inches(3.84))
    report.add_page_break()
    report.add_paragraph("Screenshot 9: Payment Methods are displayed. ")
    report.add_picture('./images/Payment-Methods.png', width=Inches(6.5), height=Inches(3.84))
    report.add_page_break()
    report.add_paragraph("Screenshot 10: The user selects the closest branch.  ")
    report.add_picture('./images/branch-selection.png', width=Inches(6.5), height=Inches(3.84))
    report.add_page_break()
    report.add_paragraph("Screenshot 11: Saving of the user’s information is initiated.")
    report.add_picture('./images/saveing-user-info.png', width=Inches(6.5), height=Inches(3.84))
    report.add_page_break()
    report.add_paragraph("Screenshot 12: Session successfully saved and instructions provided. ")
    report.add_picture('./images/success.png', width=Inches(6.5), height=Inches(3.84))
    report.add_page_break()
    report.add_paragraph("Screenshot 13: Registry item successfully created in Underwriter. ")
    report.add_page_break()
    report.add_paragraph("Screenshot 14: Premium Payment Agreement and Renewal Questions notes successfully linked to Underwriter. ")
    report.add_page_break()
    report.save('./reports/Patch-Test-Mainwebsite.docx')
    print("Report Generated Successfully")


def import_csv(user_data=r"C:\Users\Morrisons\Documents\AGIC_Innovations\Scripts\Tester\user-data\user.json"):
    data = []
    with open(user_data, 'r', encoding='utf-8-sig') as csvfile:
        reader = csv.DictReader(csvfile, delimiter=',')
        for row in reader:
            data.append(row)
    return data

def create_user():
    with open('user.json', 'w') as temp:
        user = {}
        user['trn'] = ''
        user['day'] = ''
        user['month'] = ''
        user['year'] = ''
        user['gender'] = ''
        json.dump(user,temp)
        print("Json file created successfully")
