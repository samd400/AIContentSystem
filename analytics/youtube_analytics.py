import json
import logging
import os
import config

logger = logging.getLogger(__name__)


def fetch_video_stats(video_id):
    """Fetch basic video stats from YouTube Data API."""
    import requests

    if not config.YOUTUBE_API_KEY:
        logger.warning("YOUTUBE_API_KEY not set. Cannot fetch analytics.")
        return {}

    url = "https://www.googleapis.com/youtube/v3/videos"
    params = {
        "part": "statistics,snippet",
        "id": video_id,
        "key": config.YOUTUBE_API_KEY,
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        items = response.json().get("items", [])
        if not items:
            return {}
        stats = items[0].get("statistics", {})
        logger.info("Stats for %s: %s", video_id, stats)
        return stats
    except requests.RequestException as e:
        logger.error("Failed to fetch stats: %s", e)
        return {}


def save_analytics(video_id, title, stats):
    """Append analytics entry to the analytics JSON file."""
    os.makedirs(os.path.dirname(config.PATHS["analytics"]), exist_ok=True)

    records = []
    if os.path.exists(config.PATHS["analytics"]):
        try:
            with open(config.PATHS["analytics"], "r", encoding="utf-8") as f:
                records = json.load(f)
        except (json.JSONDecodeError, ValueError):
            records = []

    records.append({
        "video_id": video_id,
        "title": title,
        "stats": stats,
    })

    with open(config.PATHS["analytics"], "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)

    logger.info("Analytics saved for video %s", video_id)
