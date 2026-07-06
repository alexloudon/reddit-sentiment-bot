"""
Minimal Reddit API client - fetches new posts from a subreddit using a
Reddit "script" app's OAuth2 credentials (password grant, the standard
flow for script-type apps).
"""
import os
import requests

REDDIT_CLIENT_ID = os.getenv("REDDIT_CLIENT_ID")
REDDIT_CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET")
REDDIT_USERNAME = os.getenv("REDDIT_USERNAME")
REDDIT_PASSWORD = os.getenv("REDDIT_PASSWORD")
REDDIT_USER_AGENT = os.getenv("REDDIT_USER_AGENT", "reddit-sentiment-demo/0.1")

TOKEN_URL = "https://www.reddit.com/api/v1/access_token"
API_BASE = "https://oauth.reddit.com"

_token = None


def _get_token() -> str:
    global _token
    if _token:
        return _token
    resp = requests.post(
        TOKEN_URL,
        auth=(REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET),
        data={
            "grant_type": "password",
            "username": REDDIT_USERNAME,
            "password": REDDIT_PASSWORD,
        },
        headers={"User-Agent": REDDIT_USER_AGENT},
        timeout=15,
    )
    resp.raise_for_status()
    _token = resp.json()["access_token"]
    return _token


def fetch_new_posts(subreddit: str, limit: int = 25) -> list:
    """Fetch the newest posts from a subreddit.
    Returns a list of {id, title, text} dicts, newest first."""
    resp = requests.get(
        f"{API_BASE}/r/{subreddit}/new",
        headers={
            "Authorization": f"Bearer {_get_token()}",
            "User-Agent": REDDIT_USER_AGENT,
        },
        params={"limit": limit},
        timeout=15,
    )
    resp.raise_for_status()
    children = resp.json()["data"]["children"]
    return [
        {
            "id": p["data"]["id"],
            "title": p["data"].get("title", ""),
            "text": p["data"].get("selftext", ""),
        }
        for p in children
    ]
