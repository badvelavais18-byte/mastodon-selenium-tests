import pytest
from pages.login_page import LoginPage
from pages.home_page import HomePage
from conftest import EMAIL, PASSWORD

class TestLikeFollow:

    def do_login(self, driver):
        login = LoginPage(driver)
        login.open()
        login.login(EMAIL, PASSWORD)
        login.is_login_successful()
        return login

    def test_like_first_post(self, driver):
        """TC21 - Like the first post"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 21: Like Post")
        print("="*50)
        self.do_login(driver)
        home = HomePage(driver)
        home.open()
        result = home.like_first_post()
        assert result is not None
        print("✅ TC21 PASSED: Post liked!")

    def test_boost_first_post(self, driver):
        """TC22 - Boost the first post"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 22: Boost Post")
        print("="*50)
        self.do_login(driver)
        home = HomePage(driver)
        home.open()
        result = home.boost_first_post()
        assert result is not None
        print("✅ TC22 PASSED: Post boosted!")

    def test_explore_then_search(self, driver):
        """TC23 - Explore then search"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 23: Explore & Search")
        print("="*50)
        self.do_login(driver)
        home = HomePage(driver)
        home.go_to_explore()
        result = home.search("mastodon")
        assert result is not None
        print("✅ TC23 PASSED: Explore & search!")

    def test_notifications_after_like(self, driver):
        """TC24 - Notifications after liking"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 24: Notifs After Like")
        print("="*50)
        self.do_login(driver)
        home = HomePage(driver)
        home.open()
        home.like_first_post()
        home.go_to_notifications()
        url = home.get_current_url()
        assert "notification" in url
        print("✅ TC24 PASSED: Notifications after like!")

    def test_full_flow(self, driver):
        """TC25 - Full user flow"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 25: Full Flow Test")
        print("="*50)
        self.do_login(driver)
        home = HomePage(driver)
        home.open()
        home.get_feed_posts()
        home.like_first_post()
        home.go_to_explore()
        home.go_to_notifications()
        url = home.get_current_url()
        assert "mastodon" in url
        print("✅ TC25 PASSED: Full flow complete!")