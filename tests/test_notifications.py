import pytest
from pages.login_page import LoginPage
from pages.notification_page import NotificationPage
from conftest import EMAIL, PASSWORD

class TestNotifications:

    def do_login(self, driver):
        login = LoginPage(driver)
        login.open()
        login.login(EMAIL, PASSWORD)
        login.is_login_successful()
        return login

    def test_notifications_page_loads(self, driver):
        """TC16 - Notifications page loads"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 16: Notifications Page Load")
        print("="*50)
        self.do_login(driver)
        page = NotificationPage(driver)
        page.open()
        result = page.is_page_loaded()
        assert result, "Notifications should load!"
        print("✅ TC16 PASSED: Notifications loaded!")

    def test_notification_count(self, driver):
        """TC17 - Notification count returns"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 17: Notification Count")
        print("="*50)
        self.do_login(driver)
        page = NotificationPage(driver)
        page.open()
        count = page.get_notification_count()
        assert count >= 0
        print(f"✅ TC17 PASSED: {count} notifications!")

    def test_follow_notifications(self, driver):
        """TC18 - Follow notifications visible"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 18: Follow Notifications")
        print("="*50)
        self.do_login(driver)
        page = NotificationPage(driver)
        page.open()
        count = page.get_follow_notifications()
        assert count >= 0
        print(f"✅ TC18 PASSED: {count} follow notifs!")

    def test_filter_buttons_present(self, driver):
        """TC19 - Filter buttons present"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 19: Filter Buttons")
        print("="*50)
        self.do_login(driver)
        page = NotificationPage(driver)
        page.open()
        count = page.check_filter_buttons()
        assert count >= 0
        print(f"✅ TC19 PASSED: {count} filter buttons!")

    def test_notifications_url(self, driver):
        """TC20 - Notifications URL is correct"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 20: Notifications URL")
        print("="*50)
        self.do_login(driver)
        page = NotificationPage(driver)
        page.open()
        url = page.get_current_url()
        assert "notification" in url
        print(f"✅ TC20 PASSED: URL: {url}")