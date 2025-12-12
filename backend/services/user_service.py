"""Service for user management"""

import logging
import uuid
from typing import Dict, Any, Optional
from datetime import datetime
from sqlalchemy.orm import Session
from backend.models import User
from backend.database import get_session

logger = logging.getLogger(__name__)


class UserService:
    """Service for user operations"""
    
    @staticmethod
    def create_user(user_data: Dict[str, Any], session: Optional[Session] = None) -> Optional[User]:
        """
        Create new user
        
        Args:
            user_data: User data dictionary
            session: Database session
        
        Returns:
            Created User object or None
        """
        if session is None:
            session = get_session()
        
        try:
            # Check if user already exists
            existing = session.query(User).filter_by(
                email=user_data.get('email')
            ).first()
            
            if existing:
                logger.warning(f"User already exists: {user_data.get('email')}")
                return existing
            
            # Create user
            user = User(
                id=str(uuid.uuid4()),
                username=user_data.get('username'),
                email=user_data.get('email'),
                password_hash=user_data.get('password_hash'),
                full_name=user_data.get('full_name'),
                avatar_url=user_data.get('avatar_url'),
                preferred_blockchains=user_data.get('preferred_blockchains', []),
                price_range_min=user_data.get('price_range_min', 0.0),
                price_range_max=user_data.get('price_range_max', 1000.0),
                preferred_themes=user_data.get('preferred_themes', []),
                email_notifications=user_data.get('email_notifications', True),
                sms_notifications=user_data.get('sms_notifications', False),
                phone_number=user_data.get('phone_number'),
                wallet_address=user_data.get('wallet_address'),
                wallet_type=user_data.get('wallet_type'),
            )
            
            session.add(user)
            session.commit()
            
            logger.info(f"✓ Created user: {user.username}")
            return user
        
        except Exception as e:
            session.rollback()
            logger.error(f"✗ Error creating user: {str(e)}")
            return None
    
    @staticmethod
    def get_user(user_id: str, session: Optional[Session] = None) -> Optional[User]:
        """
        Get user by ID
        
        Args:
            user_id: User ID
            session: Database session
        
        Returns:
            User object or None
        """
        if session is None:
            session = get_session()
        
        return session.query(User).filter_by(id=user_id).first()
    
    @staticmethod
    def get_user_by_email(email: str, session: Optional[Session] = None) -> Optional[User]:
        """
        Get user by email
        
        Args:
            email: User email
            session: Database session
        
        Returns:
            User object or None
        """
        if session is None:
            session = get_session()
        
        return session.query(User).filter_by(email=email).first()
    
    @staticmethod
    def get_user_by_username(username: str, session: Optional[Session] = None) -> Optional[User]:
        """
        Get user by username
        
        Args:
            username: Username
            session: Database session
        
        Returns:
            User object or None
        """
        if session is None:
            session = get_session()
        
        return session.query(User).filter_by(username=username).first()
    
    @staticmethod
    def update_user(user_id: str, user_data: Dict[str, Any], session: Optional[Session] = None) -> Optional[User]:
        """
        Update user
        
        Args:
            user_id: User ID
            user_data: Updated user data
            session: Database session
        
        Returns:
            Updated User object or None
        """
        if session is None:
            session = get_session()
        
        try:
            user = session.query(User).filter_by(id=user_id).first()
            
            if not user:
                logger.warning(f"User not found: {user_id}")
                return None
            
            # Update fields
            for key, value in user_data.items():
                if hasattr(user, key) and value is not None:
                    setattr(user, key, value)
            
            user.updated_at = datetime.utcnow()
            session.commit()
            
            logger.info(f"✓ Updated user: {user.username}")
            return user
        
        except Exception as e:
            session.rollback()
            logger.error(f"✗ Error updating user: {str(e)}")
            return None
    
    @staticmethod
    def update_preferences(
        user_id: str,
        preferences: Dict[str, Any],
        session: Optional[Session] = None
    ) -> Optional[User]:
        """
        Update user preferences
        
        Args:
            user_id: User ID
            preferences: Preference data
            session: Database session
        
        Returns:
            Updated User object or None
        """
        if session is None:
            session = get_session()
        
        try:
            user = session.query(User).filter_by(id=user_id).first()
            
            if not user:
                return None
            
            # Update preference fields
            if 'preferred_blockchains' in preferences:
                user.preferred_blockchains = preferences['preferred_blockchains']
            
            if 'price_range_min' in preferences:
                user.price_range_min = preferences['price_range_min']
            
            if 'price_range_max' in preferences:
                user.price_range_max = preferences['price_range_max']
            
            if 'preferred_themes' in preferences:
                user.preferred_themes = preferences['preferred_themes']
            
            if 'email_notifications' in preferences:
                user.email_notifications = preferences['email_notifications']
            
            if 'sms_notifications' in preferences:
                user.sms_notifications = preferences['sms_notifications']
            
            if 'phone_number' in preferences:
                user.phone_number = preferences['phone_number']
            
            user.updated_at = datetime.utcnow()
            session.commit()
            
            logger.info(f"✓ Updated preferences for user: {user.username}")
            return user
        
        except Exception as e:
            session.rollback()
            logger.error(f"✗ Error updating preferences: {str(e)}")
            return None
    
    @staticmethod
    def delete_user(user_id: str, session: Optional[Session] = None) -> bool:
        """
        Delete user
        
        Args:
            user_id: User ID
            session: Database session
        
        Returns:
            True if successful, False otherwise
        """
        if session is None:
            session = get_session()
        
        try:
            user = session.query(User).filter_by(id=user_id).first()
            
            if not user:
                logger.warning(f"User not found: {user_id}")
                return False
            
            session.delete(user)
            session.commit()
            
            logger.info(f"✓ Deleted user: {user_id}")
            return True
        
        except Exception as e:
            session.rollback()
            logger.error(f"✗ Error deleting user: {str(e)}")
            return False
    
    @staticmethod
    def update_last_login(user_id: str, session: Optional[Session] = None) -> bool:
        """
        Update user's last login timestamp
        
        Args:
            user_id: User ID
            session: Database session
        
        Returns:
            True if successful, False otherwise
        """
        if session is None:
            session = get_session()
        
        try:
            user = session.query(User).filter_by(id=user_id).first()
            
            if not user:
                return False
            
            user.last_login = datetime.utcnow()
            session.commit()
            
            return True
        
        except Exception as e:
            session.rollback()
            logger.error(f"✗ Error updating last login: {str(e)}")
            return False
