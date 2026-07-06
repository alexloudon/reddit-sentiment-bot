"""
Classifies whether a Reddit post contains one or more genuine bullish calls
on specific crypto tokens.
"""
import json
import os
from anthropic import Anthropic

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """You analyze Reddit posts about cryptocurrency.

Extract every genuine, specific, bullish call on a particular crypto token
from the post (not a joke, not sarcasm, not a warning/scam-alert, not vague
market commentary). A post can genuinely be bullish on more than one token -
extract each one separately.

Special case: if the post is a ranking/leaderboard/"Top N" listicle (by
trading volume, community votes, trending, market cap, etc.) rather than a
personal conviction post, extract ONLY the #1 / highest-ranked entry, not
the rest of the list - a ranking position is a much weaker signal than
someone's actual conviction.

For each genuine call, include the token's ticker symbol (e.g. "DOGE") and,
if present in the post, its contract address (a 0x... hex string).

Respond with ONLY a JSON object, no other text, in this exact shape:
{"calls": [{"token_symbol": "SYMBOL", "token_contract": "0x... or null", "confidence": 0.0 to 1.0}]}

If there is no genuine bullish call on any token, respond with {"calls": []}.
Be conservative: only include a call if you're confident it's genuine and specific.
"""


def classify(post_text: str) -> dict:
    """Returns {"calls": [{"token_symbol": str, "token_contract": str|None,
    "confidence": float}, ...]} - an empty list means no genuine bullish
    call was found in the post."""
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=500,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": post_text}],
    )
    raw = response.content[0].text.strip()

    if raw.startswith("```"):
        raw = raw.strip("`")
        if raw.lower().startswith("json"):
            raw = raw[4:]
        raw = raw.strip()

    result = json.loads(raw)
    return {"calls": result.get("calls", [])}
