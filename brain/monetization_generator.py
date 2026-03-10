import logging
import config

logger = logging.getLogger(__name__)


def add_monetization(description):
    if not config.AFFILIATE_LINK or config.AFFILIATE_LINK == "https://example.com":
        return description
    monetized = description + f"\n\n🔗 Check this out: {config.AFFILIATE_LINK}"
    logger.info("Monetization link appended")
    return monetized
