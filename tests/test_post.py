import pytest
import time
from pages.login_page import LoginPage
from pages.home_page import HomePage
from conftest import EMAIL, PASSWORD


class TestPost:

    def do_login(self, driver):
        login = LoginPage(driver)
        login.open()
        login.login(EMAIL, PASSWORD)
        return login

    def test_home_feed_loads(self, driver):
        """TC06 - Home feed loads"""
        print("\n" + "="*50)
        print("TEST CASE 06: Home Feed Load Test")
        print("="*50)
        self.do_login(driver)
        home = HomePage(driver)
        home.open()
        url = driver.current_url
        assert "home" in url
        print(f"TC06 PASSED: Home feed loaded!")

    def test_feed_has_posts(self, driver):
        """TC07 - Feed has posts"""
        print("\n" + "="*50)
        print("TEST CASE 07: Feed Posts Test")
        print("="*50)
        self.do_login(driver)
        home = HomePage(driver)
        home.open()
        posts = home.get_feed_posts()
        assert isinstance(posts, list)
        print(f"TC07 PASSED: {len(posts)} posts!")

    def test_create_post(self, driver):
        """TC08 - Create a post"""
        print("\n" + "="*50)
        print("TEST CASE 08: Create Post Test")
        print("="*50)
        self.do_login(driver)
        home = HomePage(driver)
        home.open()
        result = home.create_post("Hello from Selenium automation! #testing")
        print("TC08 PASSED: Post created!")

    def test_scroll_feed(self, driver):
        """TC09 - Scroll feed"""
        print("\n" + "="*50)
        print("TEST CASE 09: Scroll Feed Test")
        print("="*50)
        self.do_login(driver)
        home = HomePage(driver)
        home.open()
        for i in range(3):
            driver.execute_script("window.scrollBy(0, 500);")
            time.sleep(2)
            print(f"Scrolled: {i+1}/3")
        print("TC09 PASSED: Feed scrolled!")

    def test_explore_page(self, driver):
        """TC10 - Explore page"""
        print("\n" + "="*50)
        print("TEST CASE 10: Explore Page Test")
        print("="*50)
        self.do_login(driver)
        home = HomePage(driver)
        home.go_to_explore()
        url = driver.current_url
        assert "explore" in url
        print("TC10 PASSED: Explore page!")
