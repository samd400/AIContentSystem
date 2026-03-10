import requests
import logging
import config

logger = logging.getLogger(__name__)


def _call_gemini(prompt):
    url = f"{config.GEMINI_API_URL}?key={config.GEMINI_API_KEY}"
    body = {"contents": [{"parts": [{"text": prompt}]}]}
    response = requests.post(url, json=body, timeout=30)
    response.raise_for_status()
    data = response.json()
    return data["candidates"][0]["content"]["parts"][0]["text"]


def generate_hashtags(script):
    prompt = (
        f"Generate 10 viral hashtags for this YouTube Shorts content:\n{script}\n"
        "Return only the hashtags separated by spaces, starting with #."
    )

    result = _call_gemini(prompt).strip()
    hashtags = [tag for tag in result.split() if tag.startswith("#")]
    logger.info("Hashtags generated: %s", hashtags)
    return hashtags
