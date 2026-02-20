from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from xpaths import sign_in_link, login_username, login_password, login_submit

class LoginPage:
    # Use locators from xpaths.py
    SIGN_IN_LINK = sign_in_link
    USERNAME = login_username
    PASSWORD = login_password
    LOGIN_BTN = login_submit
    SIDEBAR_TOGGLE = (By.CSS_SELECTOR, "a.toggle")  # To handle any overlay toggle

    def __init__(self, driver, wait_time=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_time)

    def _safe_click(self, locator):
        """Click an element safely, scroll into view, fallback to JS click if needed"""
        elem = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", elem)
        try:
            elem.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", elem)

    def open_login(self):
        # Handle sidebar toggle if present
        try:
            toggle = self.driver.find_element(*self.SIDEBAR_TOGGLE)
            if toggle.is_displayed():
                toggle.click()
        except:
            pass  # Ignore if not present

        # Click sign-in link safely
        self._safe_click(self.SIGN_IN_LINK)

    def login(self, username, password):
        # Type username
        user = self.wait.until(EC.visibility_of_element_located(self.USERNAME))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", user)
        user.send_keys(username)

        # Type password
        pwd = self.driver.find_element(*self.PASSWORD)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", pwd)
        pwd.send_keys(password)
        self._safe_click(self.LOGIN_BTN)
