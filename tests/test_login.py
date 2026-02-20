from pages.login_page import LoginPage

def test_login_invalid_user(driver):
    login = LoginPage(driver)
    login.open_login()
    login.login("test", "test123")

    # Handle alert and assert
    alert = driver.switch_to.alert
    assert "invalid" in alert.text.lower()  # checks if alert contains "invalid"
    alert.accept()
