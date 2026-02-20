from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import time

class dropdown_checkbox_button_page:

    radio_button_click = (By.XPATH, "//a[text()='DropDown Checkbox Radio']")

    radio_button_one = (By.XPATH, "//label[contains(text(),'One')]")
    radio_button_two = (By.XPATH, "//label[contains(text(),'Two')]")
    radio_button_three = (By.XPATH, "//label[contains(text(),'Three')]")

    checkbox_button_red = (By.XPATH, "//label[contains(text(),'Red')]")
    checkbox_button_green = (By.XPATH, "//label[contains(text(),'Green')]")
    checkbox_button_blue = (By.XPATH, "//label[contains(text(),'Blue')]")

    navigation_menu_home = (By.XPATH, "//a[text()='Home']")
    navigation_menu_Animals = (By.XPATH, "//a[text()='Animals']")
    navigation_menu_Animals_mouse = (By.XPATH, "//li[@onclick='menuClick1()']/a[text()='Mouse']")
    navigation_menu_Animals_cat = (By.XPATH, "//li[@onclick='menuClick1()']/a[text()='Cat']")
    navigation_menu_Animals_fish = (By.XPATH, "//li[@onclick='menuClick1()']/a[text()='Fish']")


    def __init__(self, driver, wait_time=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_time)
    

    def radio_button_page(self):
        self.wait.until(EC.element_to_be_clickable(self.radio_button_click)).click()

    def radio_button(self):
        self.wait.until(EC.element_to_be_clickable(self.radio_button_one)).click()

        self.wait.until(EC.element_to_be_clickable(self.radio_button_two)).click()

        self.wait.until(EC.element_to_be_clickable(self.radio_button_three)).click()

    def checkbox_button(self):
        self.wait.until(EC.element_to_be_clickable(self.checkbox_button_red)).click()

        self.wait.until(EC.element_to_be_clickable(self.checkbox_button_green)).click()

        self.wait.until(EC.element_to_be_clickable(self.checkbox_button_blue)).click()

    def navigation_menu(self):
        self.wait.until(EC.element_to_be_clickable(self.navigation_menu_home)).click()

        animal_menu = self.wait.until(EC.element_to_be_clickable(self.navigation_menu_Animals))

        darg_mouse_to_animal_option = ActionChains(self.driver)
        darg_mouse_to_animal_option.move_to_element(animal_menu).perform()

        mouse_option_select = self.wait.until(EC.element_to_be_clickable(self.navigation_menu_Animals_mouse))
        mouse_option_select.click()

        cat_option_select = self.wait.until(EC.element_to_be_clickable(self.navigation_menu_Animals_cat))
        cat_option_select.click()
        time.sleep(3)

        fish_option_select = self.wait.until(EC.element_to_be_clickable(self.navigation_menu_Animals_fish))
        fish_option_select.click()
        time.sleep(3)





         