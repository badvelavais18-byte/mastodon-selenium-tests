from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

BASE_URL = "https://mastodon.social"

class LoginPage:

    EMAIL_FIELD   = (By.ID, "user_email")
    PASSWORD_FIELD= (By.ID, "user_password")
    LOGIN_BTN     = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_MSG     = (By.CSS_SELECTOR, ".flash-message, .error, [data-flash-type='error']")
    USER_MENU     = (By.CSS_SELECTOR, ".account__avatar, .navigation-panel .account")
    LOGOUT_BTN    = (By.CSS_SELECTOR, "a[href='/auth/sign_out'], button[data-method='delete']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open(self):
        print("\n" + "="*50)
        print("TESTING: Opening Mastodon Login Page")
        print("="*50)
        self.driver.get(BASE_URL + "/auth/sign_in")
        self.wait.until(EC.presence_of_element_located(self.EMAIL_FIELD))
        print("Login page loaded!")
        time.sleep(10)

    def login(self, email, password):
        print("\n" + "="*50)
        print("TESTING: Entering Email")
        print("="*50)
        try:
            field = self.wait.until(EC.element_to_be_clickable(self.EMAIL_FIELD))
            field.clear()
            field.send_keys(email)
            print(f"Email entered: {email}")
        except Exception as e:
            print(f"Email error: {e}")

        print("\n" + "="*50)
        print("TESTING: Entering Password")
        print("="*50)
        try:
            field = self.wait.until(EC.element_to_be_clickable(self.PASSWORD_FIELD))
            field.clear()
            field.send_keys(password)
            print("Password entered!")
        except Exception as e:
            print(f"Password error: {e}")

        print("\n" + "="*50)
        print("TESTING: Clicking Login Button")
        print("="*50)
        try:
            btn = self.wait.until(EC.element_to_be_clickable(self.LOGIN_BTN))
            btn.click()
            print("Login button clicked!")
        except Exception as e:
            print(f"Button error: {e}")

        print("\n" + "="*50)
        print("TESTING: Verifying Login Success")
        print("="*50)
        try:
            self.wait.until(lambda d:
                "home" in d.current_url or
                "mastodon.social/@" in d.current_url or
                "sign_in" not in d.current_url)
            url = self.driver.current_url
            print(f"Login successful!")
            print(f"   URL: {url}")
            time.sleep(10)
            return True
        except Exception as e:
            print(f"Login error: {e}")

        try:
            msg = self.wait.until(
                EC.visibility_of_element_located(self.ERROR_MSG)).text
            print(f"Error: {msg[:50]}")
            time.sleep(10)
            return msg
        except:
            print("No error message visible")
            return "invalid"

    def is_login_successful(self):
        try:
            self.wait.until(lambda d:
                "sign_in" not in d.current_url and
                "mastodon.social" in d.current_url)
            return True
        except:
            return False

    def is_on_login_page(self):
        time.sleep(5)
        url = self.driver.current_url
        result = (
            "sign_in" in url or
            "start" in url or
            "sign_out" in url or
            url == "https://mastodon.social/" or
            url.rstrip("/") == "https://mastodon.social"
        )
        print(f"On login page: {result}")
        return result

    def logout(self):
        print("\n" + "="*50)
        print("TESTING: Logging Out")
        print("="*50)
        try:
            self.driver.get(BASE_URL + "/auth/sign_out")
            time.sleep(10)
            print("Logged out!")
        except Exception as e:
            print(f"Logout error: {e}")


