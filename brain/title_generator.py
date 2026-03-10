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


def generate_title(script):
    prompt = (
        f"Generate one viral YouTube Shorts title (max 100 characters) for this script:\n{script}\n"
        "Return only the title text, nothing else."
    )

    title = _call_gemini(prompt).strip().strip('"')
    logger.info("Title generated: %s", title)
    return title
