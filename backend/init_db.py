"""Database initialization script"""

import logging
from backend.database import init_db, get_session
from backend.models import User, NFTMint
from backend.services import UserService, MintService
from datetime import datetime, timedelta
import uuid

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def seed_sample_data():
    """Seed database with sample data for testing"""
    session = get_session()
    
    try:
        # Create sample user
        user_data = {
            'username': 'demo_user',
            'email': 'demo@nftintelligence.io',
            'password_hash': 'hashed_password_here',
            'full_name': 'Demo User',
            'preferred_blockchains': ['ethereum', 'solana'],
            'price_range_min': 0.1,
            'price_range_max': 5.0,
            'preferred_themes': ['art', 'gaming'],
            'email_notifications': True,
        }
        
        user = UserService.create_user(user_data, session)
        logger.info(f"✓ Created sample user: {user.username}")
        
        # Create sample mints
        sample_mints = [
            {
                'project_name': 'Pixel Apes NFT',
                'blockchain': 'ethereum',
                'mint_date': datetime.utcnow() + timedelta(days=3),
                'mint_price': 0.5,
                'mint_price_currency': 'ETH',
                'supply_limit': 5000,
                'whitelist_required': True,
                'team_name': 'Pixel Studios',
                'team_verified': True,
                'website': 'https://pixelapes.io',
                'twitter': 'https://twitter.com/pixelapes',
                'discord': 'https://discord.gg/pixelapes',
                'description': 'Unique pixel art NFTs with utility in gaming ecosystem',
                'social_mentions': 2500,
                'twitter_followers': 45000,
                'discord_members': 12000,
                'source': 'NFT Calendar',
            },
            {
                'project_name': 'Solana Surfers',
                'blockchain': 'solana',
                'mint_date': datetime.utcnow() + timedelta(days=7),
                'mint_price': 0.1,
                'mint_price_currency': 'SOL',
                'supply_limit': 10000,
                'whitelist_required': False,
                'team_name': 'Wave Studios',
                'team_verified': True,
                'website': 'https://solanasurfers.io',
                'twitter': 'https://twitter.com/solanasurfers',
                'discord': 'https://discord.gg/solanasurfers',
                'description': 'Surfing-themed NFTs with metaverse integration',
                'social_mentions': 5000,
                'twitter_followers': 75000,
                'discord_members': 25000,
                'source': 'Twitter',
            },
            {
                'project_name': 'Polygon Punks',
                'blockchain': 'polygon',
                'mint_date': datetime.utcnow() + timedelta(days=1),
                'mint_price': 25,
                'mint_price_currency': 'USD',
                'supply_limit': 2000,
                'whitelist_required': True,
                'team_name': 'Punk Collective',
                'team_verified': False,
                'website': 'https://polygonpunks.io',
                'twitter': 'https://twitter.com/polygonpunks',
                'discord': 'https://discord.gg/polygonpunks',
                'description': 'Cyberpunk-inspired NFTs on Polygon network',
                'social_mentions': 1200,
                'twitter_followers': 18000,
                'discord_members': 5000,
                'source': 'NFT Calendar',
            },
        ]
        
        for mint_data in sample_mints:
            # Calculate scores
            from backend.utils import HypeScorer
            mint_data['hype_score'] = HypeScorer.calculate_hype_score(mint_data)
            mint_data['risk_score'] = HypeScorer.calculate_risk_score(mint_data)
            
            mint = MintService.create_mint(mint_data, session)
            logger.info(f"✓ Created sample mint: {mint.project_name}")
        
        logger.info("✓ Sample data seeded successfully")
    
    except Exception as e:
        logger.error(f"✗ Error seeding data: {str(e)}")
    
    finally:
        session.close()


if __name__ == '__main__':
    logger.info("Initializing database...")
    init_db()
    
    logger.info("Seeding sample data...")
    seed_sample_data()
    
    logger.info("✓ Database initialization complete!")
