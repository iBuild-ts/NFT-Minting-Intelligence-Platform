"""Service for managing user alerts"""

import logging
import uuid
from typing import List, Dict, Any, Optional
from datetime import datetime
from sqlalchemy.orm import Session
from backend.models import Alert, User, NFTMint, AlertType
from backend.database import get_session

logger = logging.getLogger(__name__)


class AlertService:
    """Service for alert operations"""
    
    @staticmethod
    def create_alert(
        user_id: str,
        mint_id: str,
        alert_type: str = AlertType.EMAIL.value,
        session: Optional[Session] = None
    ) -> Optional[Alert]:
        """
        Create new alert
        
        Args:
            user_id: User ID
            mint_id: Mint ID
            alert_type: Alert type (email, sms, webhook, in_app)
            session: Database session
        
        Returns:
            Created Alert object or None
        """
        if session is None:
            session = get_session()
        
        try:
            # Check if alert already exists
            existing = session.query(Alert).filter_by(
                user_id=user_id,
                mint_id=mint_id,
                alert_type=alert_type
            ).first()
            
            if existing:
                logger.info(f"Alert already exists for user {user_id} and mint {mint_id}")
                return existing
            
            # Verify user and mint exist
            user = session.query(User).filter_by(id=user_id).first()
            mint = session.query(NFTMint).filter_by(id=mint_id).first()
            
            if not user or not mint:
                logger.error("User or mint not found")
                return None
            
            # Create alert
            alert = Alert(
                id=str(uuid.uuid4()),
                user_id=user_id,
                mint_id=mint_id,
                alert_type=alert_type,
                is_active=True,
                trigger_on_live=True,
            )
            
            session.add(alert)
            session.commit()
            
            logger.info(f"✓ Created alert for user {user_id}")
            return alert
        
        except Exception as e:
            session.rollback()
            logger.error(f"✗ Error creating alert: {str(e)}")
            return None
    
    @staticmethod
    def get_user_alerts(user_id: str, session: Optional[Session] = None) -> List[Alert]:
        """
        Get all alerts for a user
        
        Args:
            user_id: User ID
            session: Database session
        
        Returns:
            List of Alert objects
        """
        if session is None:
            session = get_session()
        
        try:
            return session.query(Alert).filter_by(
                user_id=user_id,
                is_active=True
            ).all()
        
        except Exception as e:
            logger.error(f"✗ Error fetching user alerts: {str(e)}")
            return []
    
    @staticmethod
    def get_active_alerts_for_mint(mint_id: str, session: Optional[Session] = None) -> List[Alert]:
        """
        Get all active alerts for a mint
        
        Args:
            mint_id: Mint ID
            session: Database session
        
        Returns:
            List of Alert objects
        """
        if session is None:
            session = get_session()
        
        try:
            return session.query(Alert).filter_by(
                mint_id=mint_id,
                is_active=True
            ).all()
        
        except Exception as e:
            logger.error(f"✗ Error fetching alerts for mint: {str(e)}")
            return []
    
    @staticmethod
    def update_alert(
        alert_id: str,
        alert_data: Dict[str, Any],
        session: Optional[Session] = None
    ) -> Optional[Alert]:
        """
        Update alert
        
        Args:
            alert_id: Alert ID
            alert_data: Updated alert data
            session: Database session
        
        Returns:
            Updated Alert object or None
        """
        if session is None:
            session = get_session()
        
        try:
            alert = session.query(Alert).filter_by(id=alert_id).first()
            
            if not alert:
                logger.warning(f"Alert not found: {alert_id}")
                return None
            
            # Update fields
            for key, value in alert_data.items():
                if hasattr(alert, key) and value is not None:
                    setattr(alert, key, value)
            
            alert.updated_at = datetime.utcnow()
            session.commit()
            
            logger.info(f"✓ Updated alert: {alert_id}")
            return alert
        
        except Exception as e:
            session.rollback()
            logger.error(f"✗ Error updating alert: {str(e)}")
            return None
    
    @staticmethod
    def delete_alert(alert_id: str, session: Optional[Session] = None) -> bool:
        """
        Delete alert
        
        Args:
            alert_id: Alert ID
            session: Database session
        
        Returns:
            True if successful, False otherwise
        """
        if session is None:
            session = get_session()
        
        try:
            alert = session.query(Alert).filter_by(id=alert_id).first()
            
            if not alert:
                logger.warning(f"Alert not found: {alert_id}")
                return False
            
            session.delete(alert)
            session.commit()
            
            logger.info(f"✓ Deleted alert: {alert_id}")
            return True
        
        except Exception as e:
            session.rollback()
            logger.error(f"✗ Error deleting alert: {str(e)}")
            return False
    
    @staticmethod
    def trigger_alert(alert_id: str, session: Optional[Session] = None) -> bool:
        """
        Mark alert as triggered
        
        Args:
            alert_id: Alert ID
            session: Database session
        
        Returns:
            True if successful, False otherwise
        """
        if session is None:
            session = get_session()
        
        try:
            alert = session.query(Alert).filter_by(id=alert_id).first()
            
            if not alert:
                return False
            
            alert.last_triggered = datetime.utcnow()
            alert.trigger_count = (alert.trigger_count or 0) + 1
            session.commit()
            
            return True
        
        except Exception as e:
            session.rollback()
            logger.error(f"✗ Error triggering alert: {str(e)}")
            return False
