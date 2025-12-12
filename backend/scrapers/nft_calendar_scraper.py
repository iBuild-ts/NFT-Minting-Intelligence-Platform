"""NFT Calendar scraper for mining upcoming mint events"""

import logging
from typing import List, Dict, Any
from datetime import datetime
from bs4 import BeautifulSoup
from backend.scrapers.base_scraper import BaseScraper

logger = logging.getLogger(__name__)


class NFTCalendarScraper(BaseScraper):
    """Scraper for nftcalendar.io"""
    
    def __init__(self):
        super().__init__(
            name="NFT Calendar",
            source_url="https://nftcalendar.io"
        )
    
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape upcoming NFT mints from NFT Calendar
        
        Returns:
            List of mint data dictionaries
        """
        mints = []
        
        try:
            # Fetch the main page
            content = self.fetch_page(self.source_url)
            if not content:
                return mints
            
            soup = BeautifulSoup(content, 'html.parser')
            
            # Find mint event elements (adjust selector based on actual HTML structure)
            mint_elements = soup.find_all('div', class_='mint-item')
            
            logger.info(f"Found {len(mint_elements)} mint items")
            
            for element in mint_elements:
                try:
                    mint_data = self._parse_mint_element(element)
                    
                    if self.validate_mint_data(mint_data):
                        mint_data['source'] = self.name
                        mints.append(mint_data)
                
                except Exception as e:
                    logger.warning(f"Error parsing mint element: {str(e)}")
                    continue
            
            logger.info(f"✓ Successfully scraped {len(mints)} mints from {self.name}")
            return mints
        
        except Exception as e:
            logger.error(f"✗ Error scraping {self.name}: {str(e)}")
            return mints
    
    def _parse_mint_element(self, element) -> Dict[str, Any]:
        """
        Parse individual mint element
        
        Args:
            element: BeautifulSoup element
        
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
            'image_url': None,
        }
        
        # Extract project name
        name_elem = element.find('h3', class_='project-name')
        if name_elem:
            mint_data['project_name'] = name_elem.get_text(strip=True)
        
        # Extract blockchain
        blockchain_elem = element.find('span', class_='blockchain')
        if blockchain_elem:
            blockchain_text = blockchain_elem.get_text(strip=True).lower()
            mint_data['blockchain'] = self._normalize_blockchain(blockchain_text)
        
        # Extract mint date
        date_elem = element.find('span', class_='mint-date')
        if date_elem:
            date_text = date_elem.get_text(strip=True)
            mint_data['mint_date'] = self.parse_date(date_text)
        
        # Extract price
        price_elem = element.find('span', class_='mint-price')
        if price_elem:
            price_text = price_elem.get_text(strip=True)
            mint_data['mint_price'] = self._parse_price(price_text)
        
        # Extract supply
        supply_elem = element.find('span', class_='supply')
        if supply_elem:
            supply_text = supply_elem.get_text(strip=True)
            mint_data['supply_limit'] = self._parse_supply(supply_text)
        
        # Extract whitelist info
        whitelist_elem = element.find('span', class_='whitelist')
        if whitelist_elem:
            mint_data['whitelist_required'] = True
        
        # Extract social links
        links = element.find_all('a')
        for link in links:
            href = link.get('href', '')
            if 'twitter.com' in href:
                mint_data['twitter'] = href
            elif 'discord.gg' in href or 'discord.com' in href:
                mint_data['discord'] = href
            elif not href.startswith('http'):
                mint_data['website'] = href
        
        # Extract image
        img_elem = element.find('img')
        if img_elem:
            mint_data['image_url'] = img_elem.get('src')
        
        # Extract description
        desc_elem = element.find('p', class_='description')
        if desc_elem:
            mint_data['description'] = desc_elem.get_text(strip=True)
        
        return mint_data
    
    def _normalize_blockchain(self, blockchain_text: str) -> str:
        """Normalize blockchain name"""
        blockchain_map = {
            'eth': 'ethereum',
            'ethereum': 'ethereum',
            'sol': 'solana',
            'solana': 'solana',
            'poly': 'polygon',
            'polygon': 'polygon',
            'arb': 'arbitrum',
            'arbitrum': 'arbitrum',
            'opt': 'optimism',
            'optimism': 'optimism',
            'avax': 'avalanche',
            'avalanche': 'avalanche',
            'ftm': 'fantom',
            'fantom': 'fantom',
        }
        
        normalized = blockchain_map.get(blockchain_text.lower(), blockchain_text)
        return normalized
    
    def _parse_price(self, price_text: str) -> float:
        """Extract numeric price from text"""
        import re
        
        # Remove common currency symbols and text
        cleaned = re.sub(r'[^\d.]', '', price_text)
        
        try:
            return float(cleaned) if cleaned else None
        except ValueError:
            return None
    
    def _parse_supply(self, supply_text: str) -> int:
        """Extract numeric supply from text"""
        import re
        
        # Remove non-numeric characters
        cleaned = re.sub(r'[^\d]', '', supply_text)
        
        try:
            return int(cleaned) if cleaned else None
        except ValueError:
            return None
