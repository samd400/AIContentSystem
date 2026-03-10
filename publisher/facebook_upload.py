import requests
import logging
import config

logger = logging.getLogger(__name__)


def upload_facebook(video_path, title, description):
    access_token = config.FACEBOOK_ACCESS_TOKEN
    page_id = config.FACEBOOK_PAGE_ID

    if not access_token or not page_id:
        logger.warning("Facebook credentials not configured. Skipping Facebook upload.")
        return None

    url = f"https://graph.facebook.com/v18.0/{page_id}/videos"

    with open(video_path, "rb") as video_file:
        r = requests.post(
            url,
            data={
                "title": title,
                "description": description,
                "access_token": access_token,
            },
            files={"source": video_file},
            timeout=120,
        )

    r.raise_for_status()
    video_id = r.json().get("id")
    logger.info("Facebook uploaded: %s", video_id)
    print("Facebook uploaded:", video_id)
    return video_id
