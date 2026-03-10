import logging

logger = logging.getLogger(__name__)


def get_trends(country="united_states"):
    try:
        from pytrends.request import TrendReq
        pytrends = TrendReq(hl="en-US", tz=360)
        data = pytrends.trending_searches(pn=country)
        trends = data[0].tolist()
        logger.info("Google Trends fetched: %d trends", len(trends))
        return trends
    except Exception as e:
        logger.warning("Could not fetch Google Trends: %s", e)
        return ["AI tools", "ChatGPT", "automation", "artificial intelligence"]
