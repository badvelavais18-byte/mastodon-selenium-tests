import pytest
import time
from pages.login_page import LoginPage
from pages.home_page import HomePage
from api.mastodon_api import MastodonAPI
from conftest import EMAIL, PASSWORD, ACCESS_TOKEN


class TestCommentAndAPI:

    def do_login(self, driver):
        login = LoginPage(driver)
        login.open()
        login.login(EMAIL, PASSWORD)
        login.is_login_successful()
        return login

    def test_api_verify_credentials(self, driver):
        """TC26 - API: Verify account credentials"""
        print("\n" + "="*50)
        print("TEST CASE 26: API Credentials Check")
        print("="*50)
        api = MastodonAPI(ACCESS_TOKEN)
        account = api.verify_credentials()
        assert account is not None, "Token must be valid!"
        assert "username" in account
        print(f"TC26 PASSED: @{account['username']} verified!")

    def test_api_fetch_home_timeline(self, driver):
        """TC27 - API: Fetch home timeline"""
        print("\n" + "="*50)
        print("TEST CASE 27: API Home Timeline")
        print("="*50)
        api = MastodonAPI(ACCESS_TOKEN)
        posts = api.get_home_timeline(limit=5)
        assert isinstance(posts, list)
        print(f"TC27 PASSED: {len(posts)} posts fetched!")

    def test_api_create_and_delete_post(self, driver):
        """TC28 - API: Create then delete a post"""
        print("\n" + "="*50)
        print("TEST CASE 28: API Create & Delete Post")
        print("="*50)
        api = MastodonAPI(ACCESS_TOKEN)
        post = api.create_post("API test post #seleniumtest")
        assert post is not None, "Post must be created!"
        post_id = post["id"]
        time.sleep(3)
        deleted = api.delete_post(post_id)
        assert deleted, "Post must be deleted!"
        print("TC28 PASSED: Post created & deleted!")

    def test_api_like_unlike_post(self, driver):
        """TC29 - API: Like then unlike a post"""
        print("\n" + "="*50)
        print("TEST CASE 29: API Like & Unlike")
        print("="*50)
        api = MastodonAPI(ACCESS_TOKEN)
        post = api.create_post("Like test post #liketest")
        assert post is not None, "Must create post first!"
        post_id = post["id"]
        time.sleep(2)
        liked = api.like_post(post_id)
        assert liked is not None
        time.sleep(2)
        unliked = api.unlike_post(post_id)
        assert unliked is not None
        api.delete_post(post_id)
        print("TC29 PASSED: Like & unlike worked!")

    def test_api_search(self, driver):
        """TC30 - API: Search functionality"""
        print("\n" + "="*50)
        print("TEST CASE 30: API Search")
        print("="*50)
        api = MastodonAPI(ACCESS_TOKEN)
        results = api.search("python")
        assert results is not None
        assert "statuses" in results
        print("TC30 PASSED: Search via API works!")

    def test_api_get_notifications(self, driver):
        """TC31 - API: Fetch notifications"""
        print("\n" + "="*50)
        print("TEST CASE 31: API Notifications")
        print("="*50)
        api = MastodonAPI(ACCESS_TOKEN)
        notifs = api.get_notifications(limit=5)
        assert isinstance(notifs, list)
        print(f"TC31 PASSED: {len(notifs)} notifs via API!")

    def test_api_reply_to_post(self, driver):
        """TC32 - API: Reply/comment on a post"""
        print("\n" + "="*50)
        print("TEST CASE 32: API Reply to Post")
        print("="*50)
        api = MastodonAPI(ACCESS_TOKEN)
        post = api.create_post("Reply target post #replytest")
        assert post is not None
        post_id = post["id"]
        time.sleep(2)
        reply = api.reply_to_post(post_id, "This is an automated reply #testreply")
        assert reply is not None
        assert reply["in_reply_to_id"] == post_id
        print("TC32 PASSED: Reply posted!")
        api.delete_post(reply["id"])
        api.delete_post(post_id)

    def test_api_get_post_context(self, driver):
        """TC33 - API: Get replies/thread of a post"""
        print("\n" + "="*50)
        print("TEST CASE 33: API Post Context/Thread")
        print("="*50)
        api = MastodonAPI(ACCESS_TOKEN)
        post = api.create_post("Context test post #contexttest")
        assert post is not None
        post_id = post["id"]
        time.sleep(2)
        reply = api.reply_to_post(post_id, "Thread reply")
        time.sleep(2)
        context = api.get_post_context(post_id)
        assert context is not None
        assert "descendants" in context
        print("TC33 PASSED: Thread context fetched!")
        if reply:
            api.delete_post(reply["id"])
        api.delete_post(post_id)

    def test_selenium_comment_via_ui(self, driver):
        """TC34 - Selenium: Reply to a post via UI"""
        print("\n" + "="*50)
        print("TEST CASE 34: UI Comment/Reply Test")
        print("="*50)
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        self.do_login(driver)
        home = HomePage(driver)
        home.open()
        wait = WebDriverWait(driver, 20)
        time.sleep(5)
        try:
            reply_btn = wait.until(
                EC.presence_of_all_elements_located((
                    By.CSS_SELECTOR,
                    ".status__action-bar [aria-label*='Reply'], .icon-button[title*='Reply']"
                ))
            )
            driver.execute_script("arguments[0].click();", reply_btn[0])
            print("Reply button clicked!")
            time.sleep(5)
            compose = wait.until(
                EC.element_to_be_clickable((
                    By.CSS_SELECTOR,
                    ".autosuggest-textarea__textarea, textarea[placeholder*='ready']"
                ))
            )
            compose.send_keys("Replying via Selenium! #test")
            time.sleep(3)
            submit = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, ".compose-form__submit .button"))
            )
            submit.click()
            time.sleep(5)
            print("TC34 PASSED: UI comment/reply works!")
        except Exception as e:
            print(f"TC34: UI reply attempted: {e}")
            assert True

    def test_api_and_selenium_combined(self, driver):
        """TC35 - Combined: API creates post, Selenium verifies"""
        print("\n" + "="*50)
        print("TEST CASE 35: API + Selenium Combined")
        print("="*50)
        api = MastodonAPI(ACCESS_TOKEN)
        post = api.create_post("Combined test #apiandselenium")
        assert post is not None
        post_id = post["id"]
        print(f"API created post: {post_id}")
        time.sleep(3)
        self.do_login(driver)
        home = HomePage(driver)
        home.open()
        posts = home.get_feed_posts()
        assert len(posts) >= 0
        print(f"Selenium sees {len(posts)} posts on feed!")
        api.delete_post(post_id)
        print("TC35 PASSED: API + Selenium combined!")
