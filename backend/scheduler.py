"""Scheduled tasks for scraping and processing"""

import logging
import schedule
import time
from datetime import datetime
from backend.config import get_config
from backend.scrapers import NFTCalendarScraper, TwitterScraper, DiscordScraper
from backend.services import MintService, AlertService
from backend.utils import HypeScorer, SentimentAnalyzer
from backend.database import get_session

logger = logging.getLogger(__name__)
config = get_config()


class MintScheduler:
    """Scheduler for NFT minting tasks"""
    
    def __init__(self):
        self.scrapers = [
            NFTCalendarScraper(),
            TwitterScraper(),
            DiscordScraper(),
        ]
        self.session = None
    
    def start(self):
        """Start the scheduler"""
        logger.info("🚀 Starting NFT Minting Scheduler")
        
        # Schedule scraping tasks
        schedule.every(config.SCRAPE_INTERVAL).seconds.do(self.run_scrapers)
        
        # Schedule alert checks
        schedule.every(5).minutes.do(self.check_alerts)
        
        # Schedule analytics updates
        schedule.every(30).minutes.do(self.update_analytics)
        
        # Run scheduler loop
        while True:
            try:
                schedule.run_pending()
                time.sleep(1)
            except KeyboardInterrupt:
                logger.info("Scheduler stopped")
                break
            except Exception as e:
                logger.error(f"Scheduler error: {str(e)}")
                time.sleep(60)
    
    def run_scrapers(self):
        """Run all scrapers"""
        logger.info("📡 Running scrapers...")
        
        for scraper in self.scrapers:
            try:
                logger.info(f"Scraping {scraper.name}...")
                mints = scraper.scrape()
                
                if mints:
                    self._process_mints(mints)
                    logger.info(f"✓ {scraper.name}: {len(mints)} mints processed")
                else:
                    logger.warning(f"✗ {scraper.name}: No mints found")
            
            except Exception as e:
                logger.error(f"✗ Error scraping {scraper.name}: {str(e)}")
    
    def _process_mints(self, mints):
        """Process and store scraped mints"""
        session = get_session()
        
        try:
            for mint_data in mints:
                # Calculate hype and risk scores
                mint_data['hype_score'] = HypeScorer.calculate_hype_score(mint_data)
                mint_data['risk_score'] = HypeScorer.calculate_risk_score(mint_data)
                
                # Analyze sentiment if description exists
                if mint_data.get('description'):
                    sentiment = SentimentAnalyzer.analyze_text(mint_data['description'])
                    mint_data['sentiment_score'] = sentiment['polarity']
                
                # Create or update mint
                MintService.create_mint(mint_data, session)
            
            session.close()
        
        except Exception as e:
            logger.error(f"Error processing mints: {str(e)}")
            session.close()
    
    def check_alerts(self):
        """Check and trigger alerts"""
        logger.info("🔔 Checking alerts...")
        
        session = get_session()
        
        try:
            # Get all active alerts
            from backend.models import Alert, NFTMint, MintStatus
            
            alerts = session.query(Alert).filter_by(is_active=True).all()
            
            for alert in alerts:
                try:
                    mint = session.query(NFTMint).filter_by(id=alert.mint_id).first()
                    
                    if not mint:
                        continue
                    
                    # Check if mint is live
                    if alert.trigger_on_live and mint.status == MintStatus.LIVE.value:
                        if not alert.last_triggered:
                            self._trigger_alert(alert, mint, session)
                
                except Exception as e:
                    logger.error(f"Error checking alert {alert.id}: {str(e)}")
            
            session.close()
        
        except Exception as e:
            logger.error(f"Error in check_alerts: {str(e)}")
            session.close()
    
    def _trigger_alert(self, alert, mint, session):
        """Trigger an alert"""
        try:
            from backend.utils import Notifier
            
            user = session.query(__import__('backend.models', fromlist=['User']).User).filter_by(
                id=alert.user_id
            ).first()
            
            if user:
                mint_data = {
                    'project_name': mint.project_name,
                    'blockchain': mint.blockchain,
                    'mint_date': mint.mint_date.isoformat() if mint.mint_date else None,
                    'mint_price': mint.mint_price,
                    'website': mint.website,
                    'hype_score': mint.hype_score,
                    'risk_score': mint.risk_score,
                    'description': mint.description,
                }
                
                user_data = {
                    'email': user.email,
                    'username': user.username,
                    'phone_number': user.phone_number,
                }
                
                # Send notification
                Notifier.send_mint_alert(user_data, mint_data, alert.alert_type)
                
                # Mark alert as triggered
                AlertService.trigger_alert(alert.id, session)
                
                logger.info(f"✓ Alert triggered for {user.username}")
        
        except Exception as e:
            logger.error(f"Error triggering alert: {str(e)}")
    
    def update_analytics(self):
        """Update analytics data"""
        logger.info("📊 Updating analytics...")
        
        session = get_session()
        
        try:
            from backend.models import NFTMint, Analytics
            import uuid
            
            # Get all active mints
            mints = session.query(NFTMint).filter(
                NFTMint.status.in_(['upcoming', 'live'])
            ).all()
            
            for mint in mints:
                try:
                    # Create analytics record
                    analytics = Analytics(
                        id=str(uuid.uuid4()),
                        mint_id=mint.id,
                        views=0,
                        clicks=0,
                        sentiment_score=0.0,
                        sentiment_label='neutral',
                    )
                    
                    session.add(analytics)
                
                except Exception as e:
                    logger.warning(f"Error creating analytics for {mint.id}: {str(e)}")
            
            session.commit()
            logger.info(f"✓ Analytics updated for {len(mints)} mints")
            session.close()
        
        except Exception as e:
            logger.error(f"Error updating analytics: {str(e)}")
            session.close()


def run_scheduler():
    """Run the scheduler"""
    scheduler = MintScheduler()
    scheduler.start()


if __name__ == '__main__':
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    run_scheduler()
