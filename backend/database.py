"""Database initialization and management"""

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool
from backend.config import get_config
from backend.models import Base

config = get_config()


def get_engine():
    """Create database engine based on configuration"""
    if config.DB_TYPE == 'sqlite':
        # SQLite configuration
        engine = create_engine(
            config.DATABASE_URL,
            connect_args={'check_same_thread': False},
            poolclass=StaticPool,
            echo=config.DEBUG
        )
    else:
        # PostgreSQL or other databases
        engine = create_engine(
            config.DATABASE_URL,
            echo=config.DEBUG,
            pool_pre_ping=True
        )
    
    return engine


def init_db():
    """Initialize database tables"""
    engine = get_engine()
    Base.metadata.create_all(bind=engine)
    print("✓ Database initialized successfully")
    return engine


def get_session() -> Session:
    """Get database session"""
    engine = get_engine()
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    return SessionLocal()


def drop_all():
    """Drop all tables (use with caution!)"""
    engine = get_engine()
    Base.metadata.drop_all(bind=engine)
    print("✓ All tables dropped")


if __name__ == "__main__":
    init_db()
