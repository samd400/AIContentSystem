import pyttsx3
import logging
import config

logger = logging.getLogger(__name__)


def generate_voice():
    with open(config.PATHS["scripts"], "r", encoding="utf-8") as f:
        script = f.read()

    if not script.strip():
        raise ValueError("Script is empty – cannot generate voice.")

    engine = pyttsx3.init()
    engine.save_to_file(script, config.PATHS["audio"])
    engine.runAndWait()

    logger.info("Voice generated: %s", config.PATHS["audio"])
    print("Voice generated:", config.PATHS["audio"])
