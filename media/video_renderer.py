import subprocess
import sys
import logging
import config

logger = logging.getLogger(__name__)


def render_video():
    cmd = [
        "ffmpeg", "-y",
        "-loop", "1",
        "-i", config.BACKGROUND_VIDEO,
        "-i", config.PATHS["audio"],
        "-vf", f"subtitles={config.PATHS['subtitle']}",
        "-c:v", "libx264",
        "-c:a", "aac",
        "-shortest",
        config.PATHS["video"],
    ]

    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        logger.info("Video rendered: %s", config.PATHS["video"])
        print("Video rendered:", config.PATHS["video"])
    except subprocess.CalledProcessError as e:
        logger.error("FFmpeg error:\n%s", e.stderr)
        raise RuntimeError(f"Video rendering failed: {e.stderr}") from e
    except FileNotFoundError:
        raise RuntimeError(
            "ffmpeg not found. Install it from https://ffmpeg.org/download.html"
        )
