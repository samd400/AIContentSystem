import config
import textwrap
import logging

logger = logging.getLogger(__name__)


def _seconds_to_srt_time(seconds):
    """Convert total seconds to SRT timestamp HH:MM:SS,mmm."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds - int(seconds)) * 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"


def generate_subtitle():
    with open(config.PATHS["scripts"], "r", encoding="utf-8") as f:
        text = f.read()

    lines = textwrap.wrap(text, 40)

    with open(config.PATHS["subtitle"], "w", encoding="utf-8") as srt:
        start_time = 0.0
        duration = 3.0

        for i, line in enumerate(lines):
            end_time = start_time + duration
            srt.write(f"{i + 1}\n")
            srt.write(f"{_seconds_to_srt_time(start_time)} --> {_seconds_to_srt_time(end_time)}\n")
            srt.write(line + "\n\n")
            start_time = end_time

    logger.info("Subtitles generated: %s", config.PATHS["subtitle"])
    print("Subtitles generated:", config.PATHS["subtitle"])
