import json
import logging
import os
import config

logger = logging.getLogger(__name__)


def analyze():
    """Read saved analytics and print a performance summary."""
    if not os.path.exists(config.PATHS["analytics"]):
        print("No analytics data found.")
        return

    with open(config.PATHS["analytics"], "r", encoding="utf-8") as f:
        records = json.load(f)

    if not records:
        print("Analytics file is empty.")
        return

    print(f"\n=== Performance Summary ({len(records)} videos) ===")
    for rec in records:
        vid = rec.get("video_id", "unknown")
        title = rec.get("title", "")[:60]
        stats = rec.get("stats", {})
        views = stats.get("viewCount", "N/A")
        likes = stats.get("likeCount", "N/A")
        print(f"  [{vid}] {title}")
        print(f"    Views: {views}  |  Likes: {likes}")
