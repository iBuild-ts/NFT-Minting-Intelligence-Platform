"""Data models for NFT Minting Platform"""

from datetime import datetime
from enum import Enum
from sqlalchemy import Column, String, Integer, Float, DateTime, Boolean, Text, ForeignKey, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()


class BlockchainType(str, Enum):
    """Supported blockchains"""
    ETHEREUM = "ethereum"
    SOLANA = "solana"
    POLYGON = "polygon"
    ARBITRUM = "arbitrum"
    OPTIMISM = "optimism"
    AVALANCHE = "avalanche"
    FANTOM = "fantom"
    BASE = "base"


class MintStatus(str, Enum):
    """Mint status"""
    UPCOMING = "upcoming"
    LIVE = "live"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    FAILED = "failed"


class AlertType(str, Enum):
    """Alert notification types"""
    EMAIL = "email"
    SMS = "sms"
    WEBHOOK = "webhook"
    IN_APP = "in_app"


class NFTMint(Base):
    """NFT Mint Event Model"""
    __tablename__ = 'nft_mints'
    
    id = Column(String(255), primary_key=True)
    project_name = Column(String(255), nullable=False, index=True)
    description = Column(Text)
    blockchain = Column(String(50), nullable=False, index=True)
    contract_address = Column(String(255), index=True)
    
    # Mint Details
    mint_date = Column(DateTime, nullable=False, index=True)
    mint_time = Column(String(50))
    status = Column(String(50), default=MintStatus.UPCOMING.value, index=True)
    
    # Pricing
    mint_price = Column(Float)
    mint_price_currency = Column(String(50), default="USD")
    supply_limit = Column(Integer)
    
    # Requirements
    whitelist_required = Column(Boolean, default=False)
    whitelist_spots = Column(Integer)
    
    # Team & Social
    team_name = Column(String(255))
    team_verified = Column(Boolean, default=False)
    website = Column(String(500))
    twitter = Column(String(500))
    discord = Column(String(500))
    
    # Metrics
    hype_score = Column(Float, default=0.0)  # 0-100
    risk_score = Column(Float, default=0.0)  # 0-100
    social_mentions = Column(Integer, default=0)
    twitter_followers = Column(Integer, default=0)
    discord_members = Column(Integer, default=0)
    
    # Post-Mint Data
    floor_price = Column(Float)
    secondary_volume = Column(Float)
    total_volume = Column(Float)
    
    # Metadata
    image_url = Column(String(500))
    source = Column(String(255))  # Where scraped from
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    alerts = relationship("Alert", back_populates="mint", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<NFTMint {self.project_name} on {self.blockchain}>"


class User(Base):
    """User Model"""
    __tablename__ = 'users'
    
    id = Column(String(255), primary_key=True)
    username = Column(String(255), unique=True, nullable=False, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    
    # Profile
    full_name = Column(String(255))
    avatar_url = Column(String(500))
    bio = Column(Text)
    
    # Preferences
    preferred_blockchains = Column(JSON, default=[])
    price_range_min = Column(Float, default=0.0)
    price_range_max = Column(Float, default=1000.0)
    preferred_themes = Column(JSON, default=[])  # art, gaming, music, etc.
    
    # Notification Preferences
    email_notifications = Column(Boolean, default=True)
    sms_notifications = Column(Boolean, default=False)
    phone_number = Column(String(20))
    
    # Wallet Integration
    wallet_address = Column(String(255))
    wallet_type = Column(String(50))  # metamask, phantom, etc.
    
    # Account Status
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_login = Column(DateTime)
    
    # Relationships
    alerts = relationship("Alert", back_populates="user", cascade="all, delete-orphan")
    watchlist_items = relationship("Watchlist", back_populates="user", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<User {self.username}>"


class Alert(Base):
    """Alert Configuration Model"""
    __tablename__ = 'alerts'
    
    id = Column(String(255), primary_key=True)
    user_id = Column(String(255), ForeignKey('users.id'), nullable=False, index=True)
    mint_id = Column(String(255), ForeignKey('nft_mints.id'), nullable=False, index=True)
    
    # Alert Settings
    alert_type = Column(String(50), default=AlertType.EMAIL.value)
    is_active = Column(Boolean, default=True)
    
    # Trigger Conditions
    trigger_on_live = Column(Boolean, default=True)
    trigger_on_price_change = Column(Boolean, default=False)
    price_threshold = Column(Float)
    
    # Notification Details
    last_triggered = Column(DateTime)
    trigger_count = Column(Integer, default=0)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="alerts")
    mint = relationship("NFTMint", back_populates="alerts")
    
    def __repr__(self):
        return f"<Alert {self.user_id} for {self.mint_id}>"


class Watchlist(Base):
    """User Watchlist Model"""
    __tablename__ = 'watchlist'
    
    id = Column(String(255), primary_key=True)
    user_id = Column(String(255), ForeignKey('users.id'), nullable=False, index=True)
    mint_id = Column(String(255), ForeignKey('nft_mints.id'), nullable=False, index=True)
    
    # Metadata
    notes = Column(Text)
    priority = Column(Integer, default=0)  # 0-5 star rating
    
    # Timestamps
    added_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="watchlist_items")
    
    def __repr__(self):
        return f"<Watchlist {self.user_id} - {self.mint_id}>"


class ScraperLog(Base):
    """Scraper Execution Log"""
    __tablename__ = 'scraper_logs'
    
    id = Column(String(255), primary_key=True)
    source = Column(String(255), nullable=False, index=True)
    status = Column(String(50), nullable=False)  # success, failed, partial
    
    # Execution Details
    items_scraped = Column(Integer, default=0)
    items_new = Column(Integer, default=0)
    items_updated = Column(Integer, default=0)
    
    # Performance
    execution_time = Column(Float)  # seconds
    error_message = Column(Text)
    
    # Timestamps
    started_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime)
    
    def __repr__(self):
        return f"<ScraperLog {self.source} - {self.status}>"


class Analytics(Base):
    """Analytics Data Model"""
    __tablename__ = 'analytics'
    
    id = Column(String(255), primary_key=True)
    mint_id = Column(String(255), ForeignKey('nft_mints.id'), index=True)
    
    # Metrics
    views = Column(Integer, default=0)
    clicks = Column(Integer, default=0)
    alerts_sent = Column(Integer, default=0)
    
    # Sentiment
    sentiment_score = Column(Float, default=0.0)  # -1 to 1
    sentiment_label = Column(String(50))  # positive, negative, neutral
    
    # Trend Data
    trending_rank = Column(Integer)
    trend_direction = Column(String(50))  # up, down, stable
    
    # Timestamps
    recorded_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    def __repr__(self):
        return f"<Analytics {self.mint_id}>"
