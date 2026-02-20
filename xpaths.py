#Xpath link
from selenium.webdriver.common.by import By
#sign in page xpath
sign_in_link = (By.CSS_SELECTOR, "a[href='loginPortal.html']")

#login page xpath and click
login_username = (By.ID, "login_text")
login_password = (By.ID, "login_password")
login_submit = (By.ID, "login_btn")

#action page detils
#menu_tongel_link =  "a.toggle"
menu_tongel_link = "//a[@class='toggle']"
actions__link = "//nav[@id='menu']//a[normalize-space()='Actions']"
drage_source_link = "dragtarget"
drop_target_link = "droptarget"
drage_confirm_link = "//p[contains(text(),'dropped into an accepted rectangle')]"
double_click_link = "doubClickStartText"
hold_10_sec_link = "click-box"
shift_click_link = "//div[@onmousedown='isKeyPressed(event)']//p[@id='doubClickStartText']"

#tab swithc browser
browser_tab_link = '//*[@id="menu"]/ul/li[4]/a'
open_tab_button = "//input[@value='Open Tab']"

#button tab click links
open_button_link = '//*[@id="menu"]/ul/li[5]/a'
button_1st_link = '//*[@id="btn_one"]'
button_2nd_link = "btn_two"
button_3rd_link = "btn_three"
button_4th_link = "btn_four"

#dropdown_checkbox_button_page


