import requests
import time

BASE_URL = "https://mastodon.social"

class MastodonAPI:
    """
    API hooks for Mastodon using OAuth2 access token.
    Used alongside Selenium tests for setup/teardown/verification.
    """

    def __init__(self, access_token):
        self.token = access_token
        self.headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        }

    # ── AUTH ──────────────────────────────────────────
    def verify_credentials(self):
        """Check if token/account is valid"""
        print("\n🔗 API: Verifying credentials...")
        r = requests.get(
            f"{BASE_URL}/api/v1/accounts/verify_credentials",
            headers=self.headers)
        if r.status_code == 200:
            data = r.json()
            print(f"✅ API: Logged in as @{data['username']}")
            return data
        print(f"❌ API: Auth failed ({r.status_code})")
        return None

    # ── POSTS (TOOTS) ─────────────────────────────────
    def create_post(self, text, visibility="public"):
        """Create a post via API"""
        print(f"\n🔗 API: Creating post → '{text[:30]}...'")
        r = requests.post(
            f"{BASE_URL}/api/v1/statuses",
            headers=self.headers,
            json={"status": text, "visibility": visibility}
        )
        if r.status_code == 200:
            data = r.json()
            print(f"✅ API: Post created! ID: {data['id']}")
            return data
        print(f"❌ API: Post failed ({r.status_code})")
        return None

    def delete_post(self, post_id):
        """Delete a post via API"""
        print(f"\n🔗 API: Deleting post ID: {post_id}")
        r = requests.delete(
            f"{BASE_URL}/api/v1/statuses/{post_id}",
            headers=self.headers)
        if r.status_code == 200:
            print(f"✅ API: Post deleted!")
            return True
        print(f"❌ API: Delete failed ({r.status_code})")
        return False

    def get_home_timeline(self, limit=10):
        """Fetch home timeline posts"""
        print(f"\n🔗 API: Fetching home timeline...")
        r = requests.get(
            f"{BASE_URL}/api/v1/timelines/home",
            headers=self.headers,
            params={"limit": limit}
        )
        if r.status_code == 200:
            posts = r.json()
            print(f"✅ API: {len(posts)} posts fetched!")
            return posts
        print(f"❌ API: Timeline failed ({r.status_code})")
        return []

    def get_public_timeline(self, limit=10):
        """Fetch public/explore timeline"""
        print(f"\n🔗 API: Fetching public timeline...")
        r = requests.get(
            f"{BASE_URL}/api/v1/timelines/public",
            headers=self.headers,
            params={"limit": limit}
        )
        if r.status_code == 200:
            posts = r.json()
            print(f"✅ API: {len(posts)} public posts!")
            return posts
        print(f"❌ API: Public timeline failed ({r.status_code})")
        return []

    # ── COMMENTS / REPLIES ────────────────────────────
    def reply_to_post(self, post_id, text):
        """Reply/comment on a post via API"""
        print(f"\n🔗 API: Replying to post ID: {post_id}")
        r = requests.post(
            f"{BASE_URL}/api/v1/statuses",
            headers=self.headers,
            json={
                "status": text,
                "in_reply_to_id": post_id,
                "visibility": "public"
            }
        )
        if r.status_code == 200:
            data = r.json()
            print(f"✅ API: Reply posted! ID: {data['id']}")
            return data
        print(f"❌ API: Reply failed ({r.status_code})")
        return None

    def get_post_context(self, post_id):
        """Get replies/thread context of a post"""
        print(f"\n🔗 API: Getting context for post: {post_id}")
        r = requests.get(
            f"{BASE_URL}/api/v1/statuses/{post_id}/context",
            headers=self.headers)
        if r.status_code == 200:
            data = r.json()
            print(f"✅ API: {len(data['descendants'])} replies found!")
            return data
        print(f"❌ API: Context failed ({r.status_code})")
        return None

    # ── LIKES ─────────────────────────────────────────
    def like_post(self, post_id):
        """Like/favourite a post via API"""
        print(f"\n🔗 API: Liking post ID: {post_id}")
        r = requests.post(
            f"{BASE_URL}/api/v1/statuses/{post_id}/favourite",
            headers=self.headers)
        if r.status_code == 200:
            print(f"✅ API: Post liked!")
            return r.json()
        print(f"❌ API: Like failed ({r.status_code})")
        return None

    def unlike_post(self, post_id):
        """Unlike a post via API"""
        print(f"\n🔗 API: Unliking post ID: {post_id}")
        r = requests.post(
            f"{BASE_URL}/api/v1/statuses/{post_id}/unfavourite",
            headers=self.headers)
        if r.status_code == 200:
            print(f"✅ API: Post unliked!")
            return r.json()
        print(f"❌ API: Unlike failed ({r.status_code})")
        return None

    # ── NOTIFICATIONS ─────────────────────────────────
    def get_notifications(self, limit=10):
        """Fetch notifications via API"""
        print(f"\n🔗 API: Fetching notifications...")
        r = requests.get(
            f"{BASE_URL}/api/v1/notifications",
            headers=self.headers,
            params={"limit": limit}
        )
        if r.status_code == 200:
            notifs = r.json()
            print(f"✅ API: {len(notifs)} notifications!")
            return notifs
        print(f"❌ API: Notifications failed ({r.status_code})")
        return []

    # ── SEARCH ────────────────────────────────────────
    def search(self, query):
        """Search posts/accounts via API"""
        print(f"\n🔗 API: Searching '{query}'...")
        r = requests.get(
            f"{BASE_URL}/api/v2/search",
            headers=self.headers,
            params={"q": query, "resolve": True}
        )
        if r.status_code == 200:
            data = r.json()
            print(f"✅ API: Search results → "
                  f"posts:{len(data['statuses'])} "
                  f"accounts:{len(data['accounts'])}")
            return data
        print(f"❌ API: Search failed ({r.status_code})")
        return None