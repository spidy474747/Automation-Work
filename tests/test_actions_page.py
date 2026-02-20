from pages.login_page import LoginPage
from pages.actions_page import ActionsPage
from pages.button_pages import button_page
from pages.drop_check_pages import dropdown_checkbox_button_page

def test_actions_flow(driver):
    # --- Login ---
    login = LoginPage(driver)
    login.open_login()
    login.login("test", "test123")

    # Handle alert after login
    alert = driver.switch_to.alert
    alert.accept()

    # --- Actions Page ---
    actions_page = ActionsPage(driver)
    actions_page.open_actions_menu()
    actions_page.drag_and_drop()
    actions_page.double_click_element()
    actions_page.hold_for_10_seconds()
    actions_page.shift_click_element()
    actions_page.browse_tab_site()

    # --- Button_page ---
    button = button_page(driver)
    button.button_tab()
    button.click_first_button()
    button.click_second_button()
    button.click_third_button()
    button.click_fourth_button()

    # --- dropdown_checkbox_button ---
    drop_check_box = dropdown_checkbox_button_page(driver)
    drop_check_box.radio_button_page()
    drop_check_box.radio_button()
    drop_check_box.checkbox_button()
    drop_check_box.navigation_menu()