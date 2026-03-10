import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY", "")
AFFILIATE_LINK = os.getenv("AFFILIATE_LINK", "https://example.com")

INSTAGRAM_ACCESS_TOKEN = os.getenv("INSTAGRAM_ACCESS_TOKEN", "")
INSTAGRAM_USER_ID = os.getenv("INSTAGRAM_USER_ID", "")

FACEBOOK_ACCESS_TOKEN = os.getenv("FACEBOOK_ACCESS_TOKEN", "")
FACEBOOK_PAGE_ID = os.getenv("FACEBOOK_PAGE_ID", "")

PATHS = {
    "scripts":       os.path.join(BASE_DIR, "storage", "scripts",    "script.txt"),
    "audio":         os.path.join(BASE_DIR, "storage", "audio",      "voice.mp3"),
    "video":         os.path.join(BASE_DIR, "storage", "video",      "video.mp4"),
    "thumbnail":     os.path.join(BASE_DIR, "storage", "thumbnails", "thumbnail.jpg"),
    "subtitle":      os.path.join(BASE_DIR, "storage", "subtitles",  "subtitle.srt"),
    "analytics":     os.path.join(BASE_DIR, "storage", "analytics",  "analytics.json"),
    "token":         os.path.join(BASE_DIR, "token.pickle"),
    "client_secret": os.path.join(BASE_DIR, "client_secret.json"),
}

BACKGROUND_VIDEO = os.path.join(BASE_DIR, "media", "background.mp4")

GEMINI_MODEL = "gemini-2.0-flash"
GEMINI_API_URL = (
    f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent"
)
