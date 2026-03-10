import requests
import urllib.parse
import logging
from PIL import Image
from io import BytesIO
import config

logger = logging.getLogger(__name__)


def generate_thumbnail(prompt=None):
    if prompt is None:
        prompt = "futuristic AI automation digital art high contrast youtube thumbnail"

    encoded_prompt = urllib.parse.quote(prompt)
    url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        image = Image.open(BytesIO(response.content))
        image.save(config.PATHS["thumbnail"])
        logger.info("Thumbnail created: %s", config.PATHS["thumbnail"])
        print("Thumbnail created:", config.PATHS["thumbnail"])
    except requests.RequestException as e:
        raise RuntimeError(f"Failed to fetch thumbnail: {e}") from e
    except Exception as e:
        raise RuntimeError(f"Failed to save thumbnail: {e}") from e
