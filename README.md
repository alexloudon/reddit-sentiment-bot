# Reddit Sentiment Analysis Bot

A small bot that polls a subreddit for new posts and classifies whether
each post contains a genuine bullish call on a specific crypto token (as
opposed to jokes, sarcasm, scam warnings, or vague commentary).

## Setup

1. `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and fill in:
   - A Reddit "script" app's client ID/secret (from reddit.com/prefs/apps)
   - Your Reddit account username/password (script apps authenticate via
     the password grant)
   - An Anthropic API key (console.anthropic.com)
3. `python main.py`

## Files

- `reddit_client.py` - OAuth2 authentication and fetching new posts from a subreddit
- `classifier.py` - sends post text to Claude to extract genuine bullish token calls
- `main.py` - ties the two together and prints results
