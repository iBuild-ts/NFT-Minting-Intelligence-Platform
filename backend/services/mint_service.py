"""Service for managing NFT mint data"""

import logging
import uuid
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, desc
from backend.models import NFTMint, MintStatus
from backend.database import get_session

logger = logging.getLogger(__name__)


class MintService:
    """Service for NFT mint operations"""
    
    @staticmethod
    def create_mint(mint_data: Dict[str, Any], session: Optional[Session] = None) -> NFTMint:
        """
        Create new mint record
        
        Args:
            mint_data: Mint data dictionary
            session: Database session
        
        Returns:
            Created NFTMint object
        """
        if session is None:
            session = get_session()
        
        try:
            # Check if mint already exists
            existing = session.query(NFTMint).filter_by(
                project_name=mint_data.get('project_name'),
                blockchain=mint_data.get('blockchain'),
                mint_date=mint_data.get('mint_date')
            ).first()
            
            if existing:
                logger.info(f"Mint already exists: {mint_data.get('project_name')}")
                return existing
            
            # Create new mint
            mint = NFTMint(
                id=str(uuid.uuid4()),
                project_name=mint_data.get('project_name'),
                description=mint_data.get('description'),
                blockchain=mint_data.get('blockchain'),
                contract_address=mint_data.get('contract_address'),
                mint_date=mint_data.get('mint_date'),
                mint_time=mint_data.get('mint_time'),
                mint_price=mint_data.get('mint_price'),
                mint_price_currency=mint_data.get('mint_price_currency', 'USD'),
                supply_limit=mint_data.get('supply_limit'),
                whitelist_required=mint_data.get('whitelist_required', False),
                whitelist_spots=mint_data.get('whitelist_spots'),
                team_name=mint_data.get('team_name'),
                team_verified=mint_data.get('team_verified', False),
                website=mint_data.get('website'),
                twitter=mint_data.get('twitter'),
                discord=mint_data.get('discord'),
                image_url=mint_data.get('image_url'),
                source=mint_data.get('source'),
            )
            
            session.add(mint)
            session.commit()
            
            logger.info(f"✓ Created mint: {mint.project_name}")
            return mint
        
        except Exception as e:
            session.rollback()
            logger.error(f"✗ Error creating mint: {str(e)}")
            raise
    
    @staticmethod
    def update_mint(mint_id: str, mint_data: Dict[str, Any], session: Optional[Session] = None) -> Optional[NFTMint]:
        """
        Update existing mint record
        
        Args:
            mint_id: Mint ID
            mint_data: Updated mint data
            session: Database session
        
        Returns:
            Updated NFTMint object or None
        """
        if session is None:
            session = get_session()
        
        try:
            mint = session.query(NFTMint).filter_by(id=mint_id).first()
            
            if not mint:
                logger.warning(f"Mint not found: {mint_id}")
                return None
            
            # Update fields
            for key, value in mint_data.items():
                if hasattr(mint, key) and value is not None:
                    setattr(mint, key, value)
            
            mint.last_updated = datetime.utcnow()
            session.commit()
            
            logger.info(f"✓ Updated mint: {mint.project_name}")
            return mint
        
        except Exception as e:
            session.rollback()
            logger.error(f"✗ Error updating mint: {str(e)}")
            raise
    
    @staticmethod
    def get_mint(mint_id: str, session: Optional[Session] = None) -> Optional[NFTMint]:
        """
        Get mint by ID
        
        Args:
            mint_id: Mint ID
            session: Database session
        
        Returns:
            NFTMint object or None
        """
        if session is None:
            session = get_session()
        
        return session.query(NFTMint).filter_by(id=mint_id).first()
    
    @staticmethod
    def get_upcoming_mints(
        days_ahead: int = 30,
        blockchain: Optional[str] = None,
        session: Optional[Session] = None
    ) -> List[NFTMint]:
        """
        Get upcoming mints
        
        Args:
            days_ahead: Number of days to look ahead
            blockchain: Filter by blockchain
            session: Database session
        
        Returns:
            List of NFTMint objects
        """
        if session is None:
            session = get_session()
        
        try:
            now = datetime.utcnow()
            future = now + timedelta(days=days_ahead)
            
            query = session.query(NFTMint).filter(
                and_(
                    NFTMint.mint_date >= now,
                    NFTMint.mint_date <= future,
                    NFTMint.status.in_([MintStatus.UPCOMING.value, MintStatus.LIVE.value])
                )
            )
            
            if blockchain:
                query = query.filter_by(blockchain=blockchain)
            
            return query.order_by(NFTMint.mint_date).all()
        
        except Exception as e:
            logger.error(f"✗ Error fetching upcoming mints: {str(e)}")
            return []
    
    @staticmethod
    def search_mints(
        filters: Dict[str, Any],
        session: Optional[Session] = None
    ) -> List[NFTMint]:
        """
        Search mints with filters
        
        Args:
            filters: Filter criteria
            session: Database session
        
        Returns:
            List of NFTMint objects
        """
        if session is None:
            session = get_session()
        
        try:
            query = session.query(NFTMint)
            
            # Apply filters
            if 'blockchain' in filters:
                query = query.filter_by(blockchain=filters['blockchain'])
            
            if 'min_price' in filters:
                query = query.filter(NFTMint.mint_price >= filters['min_price'])
            
            if 'max_price' in filters:
                query = query.filter(NFTMint.mint_price <= filters['max_price'])
            
            if 'status' in filters:
                query = query.filter_by(status=filters['status'])
            
            if 'whitelist_only' in filters and filters['whitelist_only']:
                query = query.filter_by(whitelist_required=True)
            
            if 'min_hype_score' in filters:
                query = query.filter(NFTMint.hype_score >= filters['min_hype_score'])
            
            if 'search_text' in filters:
                search_term = f"%{filters['search_text']}%"
                query = query.filter(
                    or_(
                        NFTMint.project_name.ilike(search_term),
                        NFTMint.description.ilike(search_term)
                    )
                )
            
            return query.order_by(desc(NFTMint.hype_score)).all()
        
        except Exception as e:
            logger.error(f"✗ Error searching mints: {str(e)}")
            return []
    
    @staticmethod
    def get_trending_mints(limit: int = 10, session: Optional[Session] = None) -> List[NFTMint]:
        """
        Get trending mints by hype score
        
        Args:
            limit: Number of mints to return
            session: Database session
        
        Returns:
            List of NFTMint objects
        """
        if session is None:
            session = get_session()
        
        try:
            return session.query(NFTMint).filter(
                NFTMint.status.in_([MintStatus.UPCOMING.value, MintStatus.LIVE.value])
            ).order_by(desc(NFTMint.hype_score)).limit(limit).all()
        
        except Exception as e:
            logger.error(f"✗ Error fetching trending mints: {str(e)}")
            return []
    
    @staticmethod
    def delete_mint(mint_id: str, session: Optional[Session] = None) -> bool:
        """
        Delete mint record
        
        Args:
            mint_id: Mint ID
            session: Database session
        
        Returns:
            True if successful, False otherwise
        """
        if session is None:
            session = get_session()
        
        try:
            mint = session.query(NFTMint).filter_by(id=mint_id).first()
            
            if not mint:
                logger.warning(f"Mint not found: {mint_id}")
                return False
            
            session.delete(mint)
            session.commit()
            
            logger.info(f"✓ Deleted mint: {mint_id}")
            return True
        
        except Exception as e:
            session.rollback()
            logger.error(f"✗ Error deleting mint: {str(e)}")
            return False
