"""Hype score calculation for NFT projects"""

import logging
from typing import Dict, Any
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class HypeScorer:
    """Calculate hype scores for NFT mints"""
    
    # Scoring weights
    WEIGHTS = {
        'social_mentions': 0.25,
        'twitter_followers': 0.20,
        'discord_members': 0.20,
        'team_verified': 0.15,
        'whitelist_required': 0.10,
        'supply_limit': 0.10,
    }
    
    @staticmethod
    def calculate_hype_score(mint_data: Dict[str, Any]) -> float:
        """
        Calculate hype score for a mint (0-100)
        
        Args:
            mint_data: Mint data dictionary
        
        Returns:
            Hype score between 0 and 100
        """
        try:
            scores = {}
            
            # Social mentions score (0-25)
            mentions = mint_data.get('social_mentions', 0)
            scores['social_mentions'] = HypeScorer._score_mentions(mentions)
            
            # Twitter followers score (0-20)
            followers = mint_data.get('twitter_followers', 0)
            scores['twitter_followers'] = HypeScorer._score_followers(followers)
            
            # Discord members score (0-20)
            discord = mint_data.get('discord_members', 0)
            scores['discord_members'] = HypeScorer._score_discord(discord)
            
            # Team verified score (0-15)
            verified = mint_data.get('team_verified', False)
            scores['team_verified'] = 15 if verified else 0
            
            # Whitelist required score (0-10)
            whitelist = mint_data.get('whitelist_required', False)
            scores['whitelist_required'] = 10 if whitelist else 5
            
            # Supply limit score (0-10)
            supply = mint_data.get('supply_limit', 0)
            scores['supply_limit'] = HypeScorer._score_supply(supply)
            
            # Calculate weighted total
            total_score = sum(scores.values())
            
            # Normalize to 0-100
            hype_score = min(total_score, 100)
            
            logger.debug(f"Calculated hype score: {hype_score} (breakdown: {scores})")
            
            return round(hype_score, 2)
        
        except Exception as e:
            logger.error(f"Error calculating hype score: {str(e)}")
            return 0.0
    
    @staticmethod
    def _score_mentions(mentions: int) -> float:
        """Score based on social mentions"""
        if mentions >= 10000:
            return 25
        elif mentions >= 5000:
            return 20
        elif mentions >= 1000:
            return 15
        elif mentions >= 100:
            return 10
        elif mentions >= 10:
            return 5
        else:
            return 0
    
    @staticmethod
    def _score_followers(followers: int) -> float:
        """Score based on Twitter followers"""
        if followers >= 100000:
            return 20
        elif followers >= 50000:
            return 16
        elif followers >= 10000:
            return 12
        elif followers >= 1000:
            return 8
        elif followers >= 100:
            return 4
        else:
            return 0
    
    @staticmethod
    def _score_discord(members: int) -> float:
        """Score based on Discord members"""
        if members >= 50000:
            return 20
        elif members >= 10000:
            return 16
        elif members >= 1000:
            return 12
        elif members >= 100:
            return 8
        elif members >= 10:
            return 4
        else:
            return 0
    
    @staticmethod
    def _score_supply(supply: int) -> float:
        """Score based on supply limit"""
        if supply is None or supply == 0:
            return 5  # Unknown supply gets neutral score
        elif supply <= 100:
            return 10  # Very limited supply
        elif supply <= 1000:
            return 8
        elif supply <= 10000:
            return 6
        else:
            return 4  # Large supply
    
    @staticmethod
    def calculate_risk_score(mint_data: Dict[str, Any]) -> float:
        """
        Calculate risk score for a mint (0-100)
        Higher score = higher risk
        
        Args:
            mint_data: Mint data dictionary
        
        Returns:
            Risk score between 0 and 100
        """
        try:
            risk_score = 0
            
            # Check for anonymous team
            if not mint_data.get('team_name') or mint_data.get('team_name') == 'Anonymous':
                risk_score += 20
            
            # Check team verification
            if not mint_data.get('team_verified', False):
                risk_score += 15
            
            # Check for website
            if not mint_data.get('website'):
                risk_score += 10
            
            # Check for social presence
            if not mint_data.get('twitter') and not mint_data.get('discord'):
                risk_score += 15
            
            # Check for very high or very low price
            price = mint_data.get('mint_price')
            if price is not None:
                if price > 10 or price < 0.001:
                    risk_score += 10
            
            # Check for extremely limited supply
            supply = mint_data.get('supply_limit')
            if supply is not None and supply < 10:
                risk_score += 5
            
            # Check description for scam signals
            description = mint_data.get('description', '')
            scam_keywords = ['guaranteed', 'no risk', 'get rich', 'easy money']
            for keyword in scam_keywords:
                if keyword.lower() in description.lower():
                    risk_score += 10
            
            return min(risk_score, 100)
        
        except Exception as e:
            logger.error(f"Error calculating risk score: {str(e)}")
            return 50  # Default to medium risk
    
    @staticmethod
    def get_hype_category(hype_score: float) -> str:
        """
        Categorize hype score
        
        Args:
            hype_score: Hype score value
        
        Returns:
            Category string
        """
        if hype_score >= 80:
            return 'extremely_hyped'
        elif hype_score >= 60:
            return 'highly_hyped'
        elif hype_score >= 40:
            return 'moderately_hyped'
        elif hype_score >= 20:
            return 'low_hype'
        else:
            return 'minimal_hype'
