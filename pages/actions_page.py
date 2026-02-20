from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import time

class ActionsPage:

    # Menu + Actions
    MENU_TOGGLE = (By.XPATH, "//a[@class='toggle']")#(By.CSS_SELECTOR, "a.toggle")
    ACTIONS_LINK = (By.XPATH, "//nav[@id='menu']//a[normalize-space()='Actions']")

    # Drag & Drop
    DRAG_SOURCE = (By.ID, "dragtarget")
    DROP_TARGET = (By.CLASS_NAME, "droptarget")
    DRAG_CONFIRM = (By.XPATH, "//p[contains(text(),'dropped into an accepted rectangle')]")

    # Double click / hold / shift click
    DOUBLE_CLICK = (By.ID, "doubClickStartText")
    HOLD_10_SEC = (By.ID, "click-box")
    SHIFT_CLICK = (By.XPATH, "//div[@onmousedown='isKeyPressed(event)']//p[@id='doubClickStartText']")

    # Browser tab
    BROWSER_TAB_LINK = (By.XPATH, '//*[@id="menu"]/ul/li[4]/a')
    OPEN_TAB_BUTTON = (By.XPATH, "//input[@value='Open Tab']")

    # Button tab
    OPEN_BUTTON_TAB = (By.XPATH, '//*[@id="menu"]/ul/li[5]/a')
    BUTTON_1 = (By.XPATH, '//*[@id="btn_one"]')
    BUTTON_2 = (By.ID, "btn_two")
    BUTTON_3 = (By.ID, "btn_three")
    BUTTON_4 = (By.ID, "btn_four")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.actions = ActionChains(driver)

    # Example method: open Actions menu
    def open_actions_menu(self):
        menu_toggle = self.wait.until(EC.presence_of_element_located(self.MENU_TOGGLE))
        self.driver.execute_script("arguments[0].click();", menu_toggle)

        actions_link = self.wait.until(EC.presence_of_element_located(self.ACTIONS_LINK))
        self.driver.execute_script("arguments[0].click();", actions_link)
        
    # Drag & Drop method (must be indented inside class)
    def drag_and_drop(self):
        source = self.wait.until(EC.visibility_of_element_located(self.DRAG_SOURCE))
        target = self.wait.until(EC.visibility_of_element_located(self.DROP_TARGET))

        # Perform drag & drop via JS
        self.driver.execute_script("""
        const dataTransfer = new DataTransfer();
        arguments[0].dispatchEvent(new DragEvent('dragstart', {dataTransfer}));
        arguments[1].dispatchEvent(new DragEvent('dragenter', {dataTransfer}));
        arguments[1].dispatchEvent(new DragEvent('dragover', {dataTransfer}));
        arguments[1].dispatchEvent(new DragEvent('drop', {dataTransfer}));
        arguments[0].dispatchEvent(new DragEvent('dragend', {dataTransfer}));
        """, source, target)

        # Verify result
        confirm = self.wait.until(EC.visibility_of_element_located(self.DRAG_CONFIRM))
    def double_click_element(self):
        element = self.wait.until(EC.visibility_of_element_located(self.DOUBLE_CLICK))
        self.actions.double_click(element).perform()

    def hold_for_10_seconds(self):
        element = self.wait.until(EC.visibility_of_element_located(self.HOLD_10_SEC))
        self.actions.click_and_hold(element).perform()
        time.sleep(1)  # hold for 10 seconds
        self.actions.release(element).perform()

    def shift_click_element(self):
        element = self.wait.until(EC.visibility_of_element_located(self.SHIFT_CLICK))
    
        # Press SHIFT, click the element, release SHIFT
        self.actions.key_down(Keys.SHIFT).click(element).perform()
        time.sleep(1)
        # Handle alert if appears
        alert = self.wait.until(EC.alert_is_present())
        print("Alert text:", alert.text)
        alert.accept()
        # Release Shift key
        self.actions.key_up(Keys.SHIFT).perform()

    def browse_tab_site(self):
        main_window = self.driver.current_window_handle

        element = self.wait.until(EC.element_to_be_clickable(self.BROWSER_TAB_LINK))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",element)
        element.click()
        time.sleep(1)

        open_tab_btn = self.wait.until(EC.element_to_be_clickable((self.OPEN_TAB_BUTTON)))
        open_tab_btn.click()

        self.wait.until(lambda d: len(d.window_handles) > 1)

        # Switch to the new tab
        new_tab = [tab for tab in self.driver.window_handles if tab != main_window][0]
        self.driver.switch_to.window(new_tab)

        # Optional: do something in new tab
        print("New tab title:", self.driver.title)

        # Close the new tab
        self.driver.close()

        # Switch back to main tab
        self.driver.switch_to.window(main_window)
        print("Back to main tab:", self.driver.title)