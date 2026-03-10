import requests
import logging
import os
import config

logger = logging.getLogger(__name__)


def _call_gemini(prompt):
    url = f"{config.GEMINI_API_URL}?key={config.GEMINI_API_KEY}"
    body = {"contents": [{"parts": [{"text": prompt}]}]}
    response = requests.post(url, json=body, timeout=30)
    response.raise_for_status()
    data = response.json()
    return data["candidates"][0]["content"]["parts"][0]["text"]


def generate_script(idea):
    prompt = (
        f"Write a 30-second engaging YouTube Shorts video script for: {idea}\n"
        "Format: only the spoken narration text, no stage directions or brackets."
    )

    script = _call_gemini(prompt).strip()

    os.makedirs(os.path.dirname(config.PATHS["scripts"]), exist_ok=True)
    with open(config.PATHS["scripts"], "w", encoding="utf-8") as f:
        f.write(script)

    logger.info("Script generated (%d chars)", len(script))
    return script
