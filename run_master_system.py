import logging
import sys
import os

# Configure logging before any imports
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler(os.path.join(os.path.dirname(__file__), "system.log"), encoding="utf-8"),
    ],
)
logger = logging.getLogger(__name__)

# Ensure storage directories exist
import config
for path in config.PATHS.values():
    os.makedirs(os.path.dirname(path), exist_ok=True)

from brain.idea_generator import generate_idea
from brain.script_generator import generate_script
from brain.title_generator import generate_title
from brain.description_generator import generate_description
from brain.hashtag_generator import generate_hashtags

from media.voice_generator import generate_voice
from media.subtitle_generator import generate_subtitle
from media.thumbnail_generator import generate_thumbnail
from media.video_renderer import render_video

from publisher.youtube_upload import upload_video


def run():
    logger.info("=== Autonomous AI Content System Starting ===")

    try:
        logger.info("Step 1/9: Generating idea...")
        idea = generate_idea()
        logger.info("Idea: %s", idea[:100])

        logger.info("Step 2/9: Generating script...")
        script = generate_script(idea)

        logger.info("Step 3/9: Generating title...")
        title = generate_title(script)
        logger.info("Title: %s", title[:100])

        logger.info("Step 4/9: Generating description...")
        description = generate_description(script)

        logger.info("Step 5/9: Generating voice...")
        generate_voice()

        logger.info("Step 6/9: Generating subtitles...")
        generate_subtitle()

        logger.info("Step 7/9: Generating thumbnail...")
        generate_thumbnail(prompt=idea[:200] + " youtube thumbnail")

        logger.info("Step 8/9: Rendering video...")
        render_video()

        logger.info("Step 9/9: Uploading to YouTube...")
        video_id = upload_video(title, description)

        logger.info("=== FULLY AUTONOMOUS SYSTEM COMPLETE ===")
        logger.info("YouTube video ID: %s", video_id)
        print(f"\nSUCCESS! Video published: https://www.youtube.com/watch?v={video_id}")

    except Exception as e:
        logger.exception("System failed: %s", e)
        sys.exit(1)


if __name__ == "__main__":
    run()
