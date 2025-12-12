"""Service for analytics and insights"""

import logging
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from backend.models import NFTMint, Analytics, MintStatus
from backend.database import get_session

logger = logging.getLogger(__name__)


class AnalyticsService:
    """Service for analytics operations"""
    
    @staticmethod
    def get_trending_mints(
        limit: int = 10,
        days: int = 7,
        session: Optional[Session] = None
    ) -> List[Dict[str, Any]]:
        """
        Get trending mints based on hype score and activity
        
        Args:
            limit: Number of mints to return
            days: Look back period in days
            session: Database session
        
        Returns:
            List of trending mint data
        """
        if session is None:
            session = get_session()
        
        try:
            cutoff_date = datetime.utcnow() - timedelta(days=days)
            
            trending = session.query(
                NFTMint,
                func.count(Analytics.id).label('activity_count')
            ).outerjoin(
                Analytics,
                and_(
                    Analytics.mint_id == NFTMint.id,
                    Analytics.recorded_at >= cutoff_date
                )
            ).filter(
                NFTMint.status.in_([MintStatus.UPCOMING.value, MintStatus.LIVE.value])
            ).group_by(
                NFTMint.id
            ).order_by(
                desc(NFTMint.hype_score),
                desc(func.count(Analytics.id))
            ).limit(limit).all()
            
            results = []
            for mint, activity_count in trending:
                results.append({
                    'id': mint.id,
                    'project_name': mint.project_name,
                    'blockchain': mint.blockchain,
                    'hype_score': mint.hype_score,
                    'activity_count': activity_count,
                    'mint_date': mint.mint_date.isoformat() if mint.mint_date else None,
                    'social_mentions': mint.social_mentions,
                })
            
            return results
        
        except Exception as e:
            logger.error(f"✗ Error fetching trending mints: {str(e)}")
            return []
    
    @staticmethod
    def get_blockchain_distribution(session: Optional[Session] = None) -> Dict[str, int]:
        """
        Get distribution of mints by blockchain
        
        Args:
            session: Database session
        
        Returns:
            Dictionary with blockchain distribution
        """
        if session is None:
            session = get_session()
        
        try:
            distribution = session.query(
                NFTMint.blockchain,
                func.count(NFTMint.id).label('count')
            ).filter(
                NFTMint.status.in_([MintStatus.UPCOMING.value, MintStatus.LIVE.value])
            ).group_by(
                NFTMint.blockchain
            ).all()
            
            return {blockchain: count for blockchain, count in distribution}
        
        except Exception as e:
            logger.error(f"✗ Error fetching blockchain distribution: {str(e)}")
            return {}
    
    @staticmethod
    def get_price_statistics(session: Optional[Session] = None) -> Dict[str, Any]:
        """
        Get price statistics for upcoming mints
        
        Args:
            session: Database session
        
        Returns:
            Dictionary with price statistics
        """
        if session is None:
            session = get_session()
        
        try:
            mints = session.query(NFTMint).filter(
                and_(
                    NFTMint.mint_price.isnot(None),
                    NFTMint.status.in_([MintStatus.UPCOMING.value, MintStatus.LIVE.value])
                )
            ).all()
            
            if not mints:
                return {}
            
            prices = [m.mint_price for m in mints if m.mint_price]
            
            return {
                'min_price': min(prices),
                'max_price': max(prices),
                'avg_price': sum(prices) / len(prices),
                'median_price': sorted(prices)[len(prices) // 2],
                'total_count': len(prices),
            }
        
        except Exception as e:
            logger.error(f"✗ Error fetching price statistics: {str(e)}")
            return {}
    
    @staticmethod
    def get_success_rate(
        days: int = 30,
        session: Optional[Session] = None
    ) -> Dict[str, Any]:
        """
        Get success rate for completed mints
        
        Args:
            days: Look back period in days
            session: Database session
        
        Returns:
            Dictionary with success metrics
        """
        if session is None:
            session = get_session()
        
        try:
            cutoff_date = datetime.utcnow() - timedelta(days=days)
            
            total = session.query(NFTMint).filter(
                and_(
                    NFTMint.created_at >= cutoff_date,
                    NFTMint.status == MintStatus.COMPLETED.value
                )
            ).count()
            
            successful = session.query(NFTMint).filter(
                and_(
                    NFTMint.created_at >= cutoff_date,
                    NFTMint.status == MintStatus.COMPLETED.value,
                    NFTMint.floor_price.isnot(None),
                    NFTMint.floor_price > 0
                )
            ).count()
            
            success_rate = (successful / total * 100) if total > 0 else 0
            
            return {
                'total_mints': total,
                'successful_mints': successful,
                'success_rate': round(success_rate, 2),
                'period_days': days,
            }
        
        except Exception as e:
            logger.error(f"✗ Error calculating success rate: {str(e)}")
            return {}
    
    @staticmethod
    def get_hype_score_distribution(session: Optional[Session] = None) -> Dict[str, int]:
        """
        Get distribution of mints by hype score ranges
        
        Args:
            session: Database session
        
        Returns:
            Dictionary with hype score distribution
        """
        if session is None:
            session = get_session()
        
        try:
            mints = session.query(NFTMint).filter(
                NFTMint.status.in_([MintStatus.UPCOMING.value, MintStatus.LIVE.value])
            ).all()
            
            distribution = {
                '0-20': 0,
                '20-40': 0,
                '40-60': 0,
                '60-80': 0,
                '80-100': 0,
            }
            
            for mint in mints:
                score = mint.hype_score or 0
                if score < 20:
                    distribution['0-20'] += 1
                elif score < 40:
                    distribution['20-40'] += 1
                elif score < 60:
                    distribution['40-60'] += 1
                elif score < 80:
                    distribution['60-80'] += 1
                else:
                    distribution['80-100'] += 1
            
            return distribution
        
        except Exception as e:
            logger.error(f"✗ Error fetching hype score distribution: {str(e)}")
            return {}
    
    @staticmethod
    def get_upcoming_mints_by_date(
        days: int = 30,
        session: Optional[Session] = None
    ) -> List[Dict[str, Any]]:
        """
        Get upcoming mints grouped by date
        
        Args:
            days: Number of days to look ahead
            session: Database session
        
        Returns:
            List of mints grouped by date
        """
        if session is None:
            session = get_session()
        
        try:
            now = datetime.utcnow()
            future = now + timedelta(days=days)
            
            mints = session.query(NFTMint).filter(
                and_(
                    NFTMint.mint_date >= now,
                    NFTMint.mint_date <= future,
                    NFTMint.status.in_([MintStatus.UPCOMING.value, MintStatus.LIVE.value])
                )
            ).order_by(NFTMint.mint_date).all()
            
            # Group by date
            grouped = {}
            for mint in mints:
                date_key = mint.mint_date.date().isoformat()
                if date_key not in grouped:
                    grouped[date_key] = []
                
                grouped[date_key].append({
                    'id': mint.id,
                    'project_name': mint.project_name,
                    'blockchain': mint.blockchain,
                    'mint_price': mint.mint_price,
                    'hype_score': mint.hype_score,
                })
            
            return [{'date': date, 'mints': mints} for date, mints in sorted(grouped.items())]
        
        except Exception as e:
            logger.error(f"✗ Error fetching upcoming mints by date: {str(e)}")
            return []


# Import and_ for use in queries
from sqlalchemy import and_
