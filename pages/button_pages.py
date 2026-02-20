from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from xpaths import (open_button_link, button_1st_link, button_2nd_link, button_3rd_link, button_4th_link)
import time

class button_page:
    button_page_link = open_button_link
    button_1_link = button_1st_link
    button_2_link = button_2nd_link
    button_3_link = button_3rd_link
    button_4_link = button_4th_link

    def __init__(self, driver, wait_time=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_time)

    def button_tab(self):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.button_page_link))).click()
    
    def click_first_button(self):
    
        # 1st button
        button_1st_by_xpath = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.button_1_link)))
        button_1st_by_xpath.click()
        alert = self.wait.until(EC.alert_is_present())
        print("Alert text:", alert.text)
        alert.accept()

    def click_second_button(self):

        # 2nd button
        button_2st_by_javascript = self.driver.find_element(By.ID, self.button_2_link)

        # Click it using JavaScript
        self.driver.execute_script("arguments[0].click();", button_2st_by_javascript)
        alert = self.wait.until(EC.alert_is_present())
        print("Alert text:", alert.text)
        alert.accept()

    def click_third_button(self):
        
        # 3rd button
        button_3st_by_action = self.driver.find_element(By.ID, self.button_3_link)
        actions = ActionChains(self.driver)
        actions.move_to_element(button_3st_by_action).click().perform()
        # Click it using JavaScript
        alert = self.wait.until(EC.alert_is_present())
        print("Alert text:", alert.text)
        alert.accept()

    def click_fourth_button(self):

        # 4th button fo is_enable method
        button_4st_by_action = self.driver.find_element(By.ID, self.button_4_link)
        print("Is button four enable",button_4st_by_action.is_enabled())
        time.sleep(1)