from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

BASE_URL = "https://mastodon.social"

class NotificationPage:

    NOTIF_ITEMS   = (By.CSS_SELECTOR,
        ".notification, .entry")
    NOTIF_HEADER  = (By.CSS_SELECTOR,
        ".column-header__title, h1")
    FOLLOW_NOTIF  = (By.CSS_SELECTOR,
        ".notification--follow")
    LIKE_NOTIF    = (By.CSS_SELECTOR,
        ".notification--favourite")
    BOOST_NOTIF   = (By.CSS_SELECTOR,
        ".notification--reblog")
    CLEAR_BTN     = (By.CSS_SELECTOR,
        ".column-header__buttons "
        "button, .icon-button")
    FILTER_BTNS   = (By.CSS_SELECTOR,
        ".notification__filter-bar button, "
        ".filter-tab")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Opening Notifications")
        print("="*50)
        self.driver.get(
            BASE_URL + "/notifications")
        time.sleep(5)
        print("✅ Notifications page loaded!")
        print(f"   URL: {self.driver.current_url}")
        time.sleep(10)

    def is_page_loaded(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Verifying Notifications Loaded")
        print("="*50)
        try:
            self.wait.until(EC.url_contains(
                "notification"))
            print("✅ Notifications loaded!")
            time.sleep(10)
            return True
        except:
            print("❌ Notifications not loaded!")
            return False

    def get_notification_count(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Counting Notifications")
        print("="*50)
        try:
            time.sleep(5)
            items = self.driver.find_elements(
                *self.NOTIF_ITEMS)
            print(f"✅ Notifications: {len(items)}")
            time.sleep(10)
            return len(items)
        except Exception as e:
            print(f"❌ Count error: {e}")
            return 0

    def get_follow_notifications(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Checking Follow Notifications")
        print("="*50)
        try:
            items = self.driver.find_elements(
                *self.FOLLOW_NOTIF)
            print(f"✅ Follow notifs: {len(items)}")
            time.sleep(10)
            return len(items)
        except Exception as e:
            print(f"❌ Error: {e}")
            return 0

    def get_like_notifications(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Checking Like Notifications")
        print("="*50)
        try:
            items = self.driver.find_elements(
                *self.LIKE_NOTIF)
            print(f"✅ Like notifs: {len(items)}")
            time.sleep(10)
            return len(items)
        except Exception as e:
            print(f"❌ Error: {e}")
            return 0

    def get_boost_notifications(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Checking Boost Notifications")
        print("="*50)
        try:
            items = self.driver.find_elements(
                *self.BOOST_NOTIF)
            print(f"✅ Boost notifs: {len(items)}")
            time.sleep(10)
            return len(items)
        except Exception as e:
            print(f"❌ Error: {e}")
            return 0

    def check_filter_buttons(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Checking Filter Buttons")
        print("="*50)
        try:
            btns = self.driver.find_elements(
                *self.FILTER_BTNS)
            print(f"✅ Filter buttons: {len(btns)}")
            time.sleep(10)
            return len(btns)
        except Exception as e:
            print(f"❌ Filter error: {e}")
            return 0

    def get_current_url(self):
        return self.driver.current_url
