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


def generate_description(script):
    prompt = (
        f"Generate a YouTube video description with SEO keywords for this script:\n{script}\n"
        "Include relevant hashtags at the end. Keep it under 500 words."
    )

    description = _call_gemini(prompt).strip()

    # Append affiliate link if configured
    if config.AFFILIATE_LINK and config.AFFILIATE_LINK != "https://example.com":
        description += f"\n\n🔗 Recommended resources: {config.AFFILIATE_LINK}"

    logger.info("Description generated (%d chars)", len(description))
    return description
