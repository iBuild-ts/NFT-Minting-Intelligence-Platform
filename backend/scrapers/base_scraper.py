"""Base scraper class with common functionality"""

import logging
import time
import random
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from datetime import datetime
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from backend.config import get_config

logger = logging.getLogger(__name__)
config = get_config()


class BaseScraper(ABC):
    """Abstract base class for all scrapers"""
    
    def __init__(self, name: str, source_url: str):
        """
        Initialize scraper
        
        Args:
            name: Scraper name
            source_url: Source URL to scrape
        """
        self.name = name
        self.source_url = source_url
        self.session = self._create_session()
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36',
            'Mozilla/5.0 (iPhone; CPU iPhone OS 14_6 like Mac OS X) AppleWebKit/605.1.15',
        ]
    
    def _create_session(self) -> requests.Session:
        """Create requests session with retry strategy"""
        session = requests.Session()
        
        # Retry strategy
        retry_strategy = Retry(
            total=3,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "OPTIONS"]
        )
        
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        
        return session
    
    def _get_headers(self) -> Dict[str, str]:
        """Get randomized headers to avoid detection"""
        return {
            'User-Agent': random.choice(self.user_agents),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }
    
    def _get_proxy(self) -> Optional[Dict[str, str]]:
        """Get random proxy from configured list"""
        if not config.USE_PROXIES or not config.PROXY_LIST:
            return None
        
        proxy = random.choice(config.PROXY_LIST)
        return {
            'http': f'http://{proxy}',
            'https': f'http://{proxy}'
        }
    
    def _add_delay(self, min_delay: float = 1.0, max_delay: float = 5.0):
        """Add random delay between requests to avoid detection"""
        delay = random.uniform(min_delay, max_delay)
        time.sleep(delay)
    
    def fetch_page(self, url: str, **kwargs) -> Optional[str]:
        """
        Fetch page content with error handling
        
        Args:
            url: URL to fetch
            **kwargs: Additional arguments for requests.get()
        
        Returns:
            Page content or None if failed
        """
        try:
            self._add_delay()
            
            response = self.session.get(
                url,
                headers=self._get_headers(),
                proxies=self._get_proxy(),
                timeout=config.REQUEST_TIMEOUT,
                **kwargs
            )
            response.raise_for_status()
            
            logger.info(f"✓ Fetched {url}")
            return response.text
            
        except requests.RequestException as e:
            logger.error(f"✗ Failed to fetch {url}: {str(e)}")
            return None
    
    def parse_date(self, date_string: str) -> Optional[datetime]:
        """
        Parse date string to datetime
        
        Args:
            date_string: Date string to parse
        
        Returns:
            Datetime object or None
        """
        date_formats = [
            '%Y-%m-%d %H:%M:%S',
            '%Y-%m-%d',
            '%d/%m/%Y',
            '%m/%d/%Y',
            '%B %d, %Y',
            '%b %d, %Y',
        ]
        
        for fmt in date_formats:
            try:
                return datetime.strptime(date_string.strip(), fmt)
            except ValueError:
                continue
        
        logger.warning(f"Could not parse date: {date_string}")
        return None
    
    def validate_mint_data(self, mint_data: Dict[str, Any]) -> bool:
        """
        Validate mint data has required fields
        
        Args:
            mint_data: Mint data dictionary
        
        Returns:
            True if valid, False otherwise
        """
        required_fields = ['project_name', 'blockchain', 'mint_date']
        
        for field in required_fields:
            if field not in mint_data or not mint_data[field]:
                logger.warning(f"Missing required field: {field}")
                return False
        
        return True
    
    @abstractmethod
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape data from source
        
        Returns:
            List of mint data dictionaries
        """
        pass
    
    def __repr__(self):
        return f"<{self.__class__.__name__} {self.name}>"
