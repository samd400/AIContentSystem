import os
import pickle
import logging
import config

from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

logger = logging.getLogger(__name__)

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def authenticate():
    creds = None

    if os.path.exists(config.PATHS["token"]):
        with open(config.PATHS["token"], "rb") as f:
            creds = pickle.load(f)

    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
        with open(config.PATHS["token"], "wb") as f:
            pickle.dump(creds, f)

    if not creds or not creds.valid:
        if not os.path.exists(config.PATHS["client_secret"]):
            raise FileNotFoundError(
                f"client_secret.json not found at {config.PATHS['client_secret']}. "
                "Download it from Google Cloud Console."
            )
        flow = InstalledAppFlow.from_client_secrets_file(
            config.PATHS["client_secret"],
            SCOPES,
        )
        creds = flow.run_local_server(port=0)
        with open(config.PATHS["token"], "wb") as f:
            pickle.dump(creds, f)

    return build("youtube", "v3", credentials=creds)


def upload_video(title, description, tags=None, category_id="28", privacy="public"):
    if not os.path.exists(config.PATHS["video"]):
        raise FileNotFoundError(f"Video file not found: {config.PATHS['video']}")

    if tags is None:
        tags = ["AI", "Automation", "AIContent", "Shorts"]

    youtube = authenticate()

    request = youtube.videos().insert(
        part="snippet,status",
        body={
            "snippet": {
                "title": title[:100],
                "description": description[:5000],
                "tags": tags,
                "categoryId": category_id,
            },
            "status": {
                "privacyStatus": privacy,
            },
        },
        media_body=MediaFileUpload(config.PATHS["video"], chunksize=-1, resumable=True),
    )

    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            logger.info("Upload progress: %d%%", int(status.progress() * 100))

    video_id = response["id"]
    logger.info("YouTube uploaded: %s", video_id)
    print("YouTube uploaded:", video_id)
    return video_id
