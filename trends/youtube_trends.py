import requests
import logging
import config

logger = logging.getLogger(__name__)


def get_youtube_trends(query="AI", max_results=10):
    if not config.YOUTUBE_API_KEY:
        logger.warning("YOUTUBE_API_KEY not set. Returning default trends.")
        return []

    url = "https://www.googleapis.com/youtube/v3/search"
    params = {
        "part": "snippet",
        "maxResults": max_results,
        "q": query,
        "type": "video",
        "order": "viewCount",
        "key": config.YOUTUBE_API_KEY,
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()
        titles = [item["snippet"]["title"] for item in data.get("items", [])]
        logger.info("YouTube trends fetched: %d items", len(titles))
        return titles
    except requests.RequestException as e:
        logger.warning("Could not fetch YouTube trends: %s", e)
        return []
