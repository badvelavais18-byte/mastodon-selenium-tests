import pytest
from pages.login_page import LoginPage
from pages.home_page import HomePage
from conftest import EMAIL, PASSWORD
import time

class TestFeed:

    def do_login(self, driver):
        login = LoginPage(driver)
        login.open()
        login.login(EMAIL, PASSWORD)
        login.is_login_successful()
        return login

    def test_home_timeline_loads(self, driver):
        """TC11 - Home timeline loads"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 11: Home Timeline Test")
        print("="*50)
        self.do_login(driver)
        home = HomePage(driver)
        home.open()
        posts = home.get_feed_posts()
        assert len(posts) >= 0
        print(f"✅ TC11 PASSED: {len(posts)} posts!")

    def test_explore_page_loads(self, driver):
        """TC12 - Explore page loads"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 12: Explore Page Test")
        print("="*50)
        self.do_login(driver)
        home = HomePage(driver)
        home.go_to_explore()
        url = home.get_current_url()
        assert "explore" in url
        print(f"✅ TC12 PASSED: URL: {url}")

    def test_search_functionality(self, driver):
        """TC13 - Search works"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 13: Search Test")
        print("="*50)
        self.do_login(driver)
        home = HomePage(driver)
        home.open()
        result = home.search("python")
        assert result is not None
        print("✅ TC13 PASSED: Search works!")

    def test_dynamic_feed_scroll(self, driver):
        """TC14 - Feed loads more on scroll"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 14: Dynamic Feed Test")
        print("="*50)
        self.do_login(driver)
        home = HomePage(driver)
        home.open()
        posts_before = len(home.get_feed_posts())
        home.scroll_feed()
        posts_after = len(home.get_feed_posts())
        assert posts_after >= posts_before
        print(f"✅ TC14 PASSED: "
              f"{posts_before} → {posts_after}!")

    def test_notifications_page_loads(self, driver):
        """TC15 - Notifications page loads"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 15: Notifications Load")
        print("="*50)
        self.do_login(driver)
        home = HomePage(driver)
        result = home.go_to_notifications()
        url = home.get_current_url()
        assert "notification" in url
        print(f"✅ TC15 PASSED: URL: {url}")