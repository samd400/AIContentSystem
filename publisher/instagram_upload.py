import requests
import logging
import config

logger = logging.getLogger(__name__)


def upload_instagram(video_url, caption):
    access_token = config.INSTAGRAM_ACCESS_TOKEN
    ig_user_id = config.INSTAGRAM_USER_ID

    if not access_token or not ig_user_id:
        logger.warning("Instagram credentials not configured. Skipping Instagram upload.")
        return None

    # Step 1: Create media container
    container_url = f"https://graph.facebook.com/v18.0/{ig_user_id}/media"
    data = {
        "media_type": "REELS",
        "video_url": video_url,
        "caption": caption,
        "access_token": access_token,
    }

    r = requests.post(container_url, data=data, timeout=30)
    r.raise_for_status()
    creation_id = r.json().get("id")

    if not creation_id:
        raise RuntimeError(f"Instagram media container creation failed: {r.json()}")

    # Step 2: Publish the container
    publish_url = f"https://graph.facebook.com/v18.0/{ig_user_id}/media_publish"
    publish_data = {
        "creation_id": creation_id,
        "access_token": access_token,
    }

    pr = requests.post(publish_url, data=publish_data, timeout=30)
    pr.raise_for_status()

    media_id = pr.json().get("id")
    logger.info("Instagram upload published: %s", media_id)
    print("Instagram upload published:", media_id)
    return media_id
