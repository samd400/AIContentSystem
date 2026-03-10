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


def generate_idea(topic=None):
    if topic:
        prompt = f"Generate one viral YouTube Shorts idea about: {topic}. Keep it concise and engaging."
    else:
        prompt = "Generate one viral YouTube Shorts idea about AI tools. Keep it concise and engaging."

    idea = _call_gemini(prompt)
    logger.info("Idea generated: %s", idea[:100])
    return idea.strip()
