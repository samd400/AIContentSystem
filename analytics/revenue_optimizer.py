import json
import logging
import os
import config

logger = logging.getLogger(__name__)


def optimize():
    """Analyze analytics and suggest optimization strategies."""
    if not os.path.exists(config.PATHS["analytics"]):
        print("No analytics data to optimize from.")
        return

    with open(config.PATHS["analytics"], "r", encoding="utf-8") as f:
        records = json.load(f)

    if not records:
        print("No data available for optimization.")
        return

    # Find best performing video
    best = max(
        records,
        key=lambda r: int(r.get("stats", {}).get("viewCount", 0) or 0),
        default=None,
    )

    print("\n=== Revenue Optimization Insights ===")
    if best:
        print(f"Best performing video: {best.get('title', '')[:60]}")
        print(f"  Views: {best.get('stats', {}).get('viewCount', 'N/A')}")
        print(f"  Video ID: {best.get('video_id')}")
        print("\nRecommendations:")
        print("  - Create more content similar to your best performing video")
        print("  - Post at peak audience hours (typically 6–9 PM local time)")
        print("  - Use trending hashtags identified in recent uploads")
        if config.AFFILIATE_LINK and config.AFFILIATE_LINK != "https://example.com":
            print(f"  - Affiliate link active: {config.AFFILIATE_LINK}")
        else:
            print("  - Add a real affiliate link in .env to monetize descriptions")
