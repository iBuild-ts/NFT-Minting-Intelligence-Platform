"""Twitter/X scraper for NFT mint announcements and sentiment"""

import logging
from typing import List, Dict, Any
from datetime import datetime, timedelta
from backend.scrapers.base_scraper import BaseScraper
from backend.config import get_config

logger = logging.getLogger(__name__)
config = get_config()


class TwitterScraper(BaseScraper):
    """Scraper for Twitter/X NFT announcements"""
    
    def __init__(self):
        super().__init__(
            name="Twitter/X",
            source_url="https://twitter.com"
        )
        self.bearer_token = config.TWITTER_BEARER_TOKEN
    
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape NFT mint announcements from Twitter
        
        Note: This requires Twitter API v2 credentials
        
        Returns:
            List of mint data dictionaries
        """
        mints = []
        
        if not self.bearer_token:
            logger.warning("Twitter API token not configured, skipping Twitter scraper")
            return mints
        
        try:
            # Search for NFT mint announcements
            search_queries = [
                '#NFTMint',
                '#NFTDrop',
                'NFT mint live',
                'NFT launch',
            ]
            
            for query in search_queries:
                tweets = self._search_tweets(query)
                
                for tweet in tweets:
                    try:
                        mint_data = self._parse_tweet(tweet)
                        
                        if self.validate_mint_data(mint_data):
                            mint_data['source'] = self.name
                            mints.append(mint_data)
                    
                    except Exception as e:
                        logger.warning(f"Error parsing tweet: {str(e)}")
                        continue
            
            logger.info(f"✓ Successfully scraped {len(mints)} mints from {self.name}")
            return mints
        
        except Exception as e:
            logger.error(f"✗ Error scraping {self.name}: {str(e)}")
            return mints
    
    def _search_tweets(self, query: str) -> List[Dict[str, Any]]:
        """
        Search for tweets using Twitter API v2
        
        Args:
            query: Search query
        
        Returns:
            List of tweet data
        """
        tweets = []
        
        try:
            # This is a placeholder for actual Twitter API v2 integration
            # In production, use tweepy or official Twitter API client
            
            headers = {
                "Authorization": f"Bearer {self.bearer_token}",
                "User-Agent": "NFTMintingPlatform/1.0"
            }
            
            # Search for recent tweets
            url = "https://api.twitter.com/2/tweets/search/recent"
            params = {
                "query": query,
                "max_results": 100,
                "tweet.fields": "created_at,public_metrics,author_id",
                "expansions": "author_id",
                "user.fields": "username,public_metrics,verified"
            }
            
            # Note: Actual implementation would require proper API integration
            logger.info(f"Would search Twitter for: {query}")
            
        except Exception as e:
            logger.error(f"Error searching tweets: {str(e)}")
        
        return tweets
    
    def _parse_tweet(self, tweet: Dict[str, Any]) -> Dict[str, Any]:
        """
        Parse tweet for NFT mint information
        
        Args:
            tweet: Tweet data
        
        Returns:
            Mint data dictionary
        """
        mint_data = {
            'project_name': '',
            'blockchain': '',
            'mint_date': None,
            'mint_price': None,
            'supply_limit': None,
            'whitelist_required': False,
            'website': None,
            'twitter': None,
            'discord': None,
            'description': None,
            'social_mentions': 0,
        }
        
        # Extract text
        text = tweet.get('text', '')
        mint_data['description'] = text
        
        # Extract metrics
        metrics = tweet.get('public_metrics', {})
        mint_data['social_mentions'] = metrics.get('like_count', 0)
        
        # Extract author info
        author = tweet.get('author', {})
        mint_data['twitter'] = f"https://twitter.com/{author.get('username', '')}"
        mint_data['twitter_followers'] = author.get('public_metrics', {}).get('followers_count', 0)
        
        # Parse text for mint information
        self._extract_mint_info_from_text(text, mint_data)
        
        return mint_data
    
    def _extract_mint_info_from_text(self, text: str, mint_data: Dict[str, Any]):
        """
        Extract mint information from tweet text
        
        Args:
            text: Tweet text
            mint_data: Dictionary to populate
        """
        import re
        
        # Extract blockchain mentions
        blockchains = ['ethereum', 'solana', 'polygon', 'arbitrum', 'optimism', 'avalanche']
        for blockchain in blockchains:
            if blockchain.lower() in text.lower():
                mint_data['blockchain'] = blockchain
                break
        
        # Extract prices (e.g., "0.5 SOL", "0.1 ETH")
        price_pattern = r'(\d+\.?\d*)\s*(SOL|ETH|MATIC|USD)'
        price_match = re.search(price_pattern, text, re.IGNORECASE)
        if price_match:
            mint_data['mint_price'] = float(price_match.group(1))
        
        # Extract dates
        date_pattern = r'(\d{1,2}/\d{1,2}/\d{4}|\d{4}-\d{2}-\d{2})'
        date_match = re.search(date_pattern, text)
        if date_match:
            mint_data['mint_date'] = self.parse_date(date_match.group(1))
        
        # Check for whitelist mentions
        if any(word in text.lower() for word in ['whitelist', 'wl', 'allowlist']):
            mint_data['whitelist_required'] = True
        
        # Extract URLs
        url_pattern = r'https?://[^\s]+'
        urls = re.findall(url_pattern, text)
        for url in urls:
            if 'discord' in url.lower():
                mint_data['discord'] = url
            elif 'twitter' in url.lower():
                mint_data['twitter'] = url
            else:
                mint_data['website'] = url
