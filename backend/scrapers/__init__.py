"""Web scraper modules for NFT data collection"""

from backend.scrapers.base_scraper import BaseScraper
from backend.scrapers.nft_calendar_scraper import NFTCalendarScraper
from backend.scrapers.twitter_scraper import TwitterScraper
from backend.scrapers.discord_scraper import DiscordScraper

__all__ = [
    'BaseScraper',
    'NFTCalendarScraper',
    'TwitterScraper',
    'DiscordScraper',
]
