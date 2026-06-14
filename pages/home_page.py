from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

BASE_URL = "https://mastodon.social"

class HomePage:

    COMPOSE_BOX = (By.CSS_SELECTOR, ".autosuggest-textarea__textarea, textarea[placeholder]")
    SUBMIT_BTN  = (By.CSS_SELECTOR, ".compose-form__submit .button, button.primary")
    FEED_POSTS  = (By.CSS_SELECTOR, ".status__wrapper, .entry")
    LIKE_BTN    = (By.CSS_SELECTOR, ".status__action-bar button[aria-label*='Favourite'], .icon-button[aria-label*='Favourite']")
    BOOST_BTN   = (By.CSS_SELECTOR, ".status__action-bar button[aria-label*='Boost'], .icon-button[aria-label*='Boost']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open(self):
        print("\n" + "="*50)
        print("TESTING: Opening Home Feed")
        print("="*50)
        self.driver.get(BASE_URL + "/home")
        time.sleep(5)
        print(f"Home feed opened!")
        print(f"   URL: {self.driver.current_url}")

    def get_feed_posts(self):
        print("\n" + "="*50)
        print("TESTING: Loading Feed Posts")
        print("="*50)
        try:
            time.sleep(3)
            posts = self.driver.find_elements(*self.FEED_POSTS)
            print(f"Posts found: {len(posts)}")
            return posts
        except:
            print("Posts found: 0")
            return []

    def create_post(self, text):
        print("\n" + "="*50)
        print("TESTING: Creating New Post")
        print("="*50)
        try:
            box = self.wait.until(EC.element_to_be_clickable(self.COMPOSE_BOX))
            box.click()
            box.send_keys(text)
            print(f"Post text entered!")
            time.sleep(2)
            btn = self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BTN))
            btn.click()
            print(f"Post submitted!")
            time.sleep(5)
            return True
        except Exception as e:
            print(f"Post error: {e}")
            return False

    def like_first_post(self):
        print("\n" + "="*50)
        print("TESTING: Liking First Post")
        print("="*50)
        try:
            self.driver.get(BASE_URL + "/public/local")
            time.sleep(5)
            btns = self.wait.until(
                EC.presence_of_all_elements_located(self.LIKE_BTN))
            self.driver.execute_script("arguments[0].click();", btns[0])
            print("Post liked!")
            time.sleep(3)
            return True
        except Exception as e:
            print(f"Like error: {e}")
            return False

    def boost_first_post(self):
        print("\n" + "="*50)
        print("TESTING: Boosting First Post")
        print("="*50)
        try:
            self.driver.get(BASE_URL + "/public/local")
            time.sleep(5)
            btns = self.wait.until(
                EC.presence_of_all_elements_located(self.BOOST_BTN))
            self.driver.execute_script("arguments[0].click();", btns[0])
            print("Post boosted!")
            time.sleep(3)
            return True
        except Exception as e:
            print(f"Boost error: {e}")
            return False

    def go_to_explore(self):
        print("\n" + "="*50)
        print("TESTING: Opening Explore Page")
        print("="*50)
        self.driver.get(BASE_URL + "/explore")
        time.sleep(3)
        print("Explore page opened!")

    def go_to_notifications(self):
        print("\n" + "="*50)
        print("TESTING: Opening Notifications")
        print("="*50)
        self.driver.get(BASE_URL + "/notifications")
        time.sleep(3)
        print("Notifications opened!")

    def scroll_feed(self, times=3):
        for i in range(times):
            self.driver.execute_script("window.scrollBy(0, 500);")
            time.sleep(2)
            print(f"Scrolled: {i+1}/{times}")

    def get_current_url(self):
        return self.driver.current_url

    def search(self, query):
        print("\n" + "="*50)
        print(f"TESTING: Searching for '{query}'")
        print("="*50)
        try:
            search_box = self.wait.until(EC.element_to_be_clickable((
                By.CSS_SELECTOR, "input[placeholder*='Search'], .search__input"
            )))
            search_box.clear()
            search_box.send_keys(query)
            time.sleep(2)
            print(f"Search query entered: {query}")
            return True
        except Exception as e:
            print(f"Search error: {e}")
            return False


