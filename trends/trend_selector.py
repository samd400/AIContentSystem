import random
import logging

logger = logging.getLogger(__name__)


def select_best(trends):
    if not trends:
        return "AI tools for productivity"
    # Pick a random trend from top 5 to add variety
    top = trends[:5]
    selected = random.choice(top)
    logger.info("Selected trend: %s", selected)
    return selected
