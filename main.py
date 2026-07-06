"""
Polls a subreddit for new posts and classifies each one as containing a
genuine bullish crypto call or not.

Run with: python main.py
"""
import os
from dotenv import load_dotenv

load_dotenv()

import reddit_client
import classifier


def main():
    subreddit = os.getenv("SUBREDDIT", "CryptoMoonShots")
    posts = reddit_client.fetch_new_posts(subreddit, limit=10)

    for post in posts:
        text = f"{post['title']}\n{post['text']}"
        result = classifier.classify(text)
        print(f"[{post['id']}] {post['title'][:70]}")
        print(f"  calls: {result['calls']}")


if __name__ == "__main__":
    main()
