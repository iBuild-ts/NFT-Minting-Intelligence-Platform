"""Main Flask application"""

import logging
import os
from flask import Flask, jsonify
from flask_cors import CORS
from backend.config import get_config
from backend.database import init_db

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Get configuration
config = get_config()


def create_app(config_obj=None):
    """Create and configure Flask application"""
    
    app = Flask(__name__)
    
    # Load configuration
    if config_obj is None:
        config_obj = config
    
    app.config.from_object(config_obj)
    
    # Initialize database
    try:
        init_db()
    except Exception as e:
        logger.warning(f"Database initialization warning: {str(e)}")
    
    # Enable CORS
    CORS(app, resources={
        r"/api/*": {
            "origins": config.CORS_ORIGINS,
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })
    
    # Register blueprints
    from backend.api import mints_bp, alerts_bp, analytics_bp, users_bp, auth_bp
    
    app.register_blueprint(mints_bp)
    app.register_blueprint(alerts_bp)
    app.register_blueprint(analytics_bp)
    app.register_blueprint(users_bp)
    app.register_blueprint(auth_bp)
    
    # Health check endpoint
    @app.route('/health', methods=['GET'])
    def health_check():
        return jsonify({
            'status': 'healthy',
            'version': '1.0.0',
            'timestamp': __import__('datetime').datetime.utcnow().isoformat()
        }), 200
    
    # Root endpoint
    @app.route('/', methods=['GET'])
    def root():
        return jsonify({
            'name': 'NFT Minting Intelligence Platform',
            'version': '1.0.0',
            'description': 'Web scraper and intelligence platform for NFT minting events',
            'endpoints': {
                'health': '/health',
                'mints': '/api/mints',
                'alerts': '/api/alerts',
                'analytics': '/api/analytics',
                'users': '/api/users',
                'auth': '/api/auth'
            }
        }), 200
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            'error': 'Not found',
            'message': 'The requested resource was not found'
        }), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        logger.error(f"Internal server error: {str(error)}")
        return jsonify({
            'error': 'Internal server error',
            'message': 'An unexpected error occurred'
        }), 500
    
    logger.info("✓ Flask application created successfully")
    
    return app


# Create app instance
app = create_app()


# Placeholder API endpoints (to be implemented)
@app.route('/api/mints', methods=['GET'])
def get_mints():
    """Get upcoming mints"""
    from backend.services import MintService
    
    try:
        mints = MintService.get_upcoming_mints(days_ahead=30)
        
        return jsonify({
            'success': True,
            'count': len(mints),
            'data': [
                {
                    'id': m.id,
                    'project_name': m.project_name,
                    'blockchain': m.blockchain,
                    'mint_date': m.mint_date.isoformat() if m.mint_date else None,
                    'mint_price': m.mint_price,
                    'hype_score': m.hype_score,
                    'status': m.status,
                }
                for m in mints
            ]
        }), 200
    
    except Exception as e:
        logger.error(f"Error fetching mints: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/analytics/trending', methods=['GET'])
def get_trending():
    """Get trending mints"""
    from backend.services import AnalyticsService
    
    try:
        trending = AnalyticsService.get_trending_mints(limit=10)
        
        return jsonify({
            'success': True,
            'count': len(trending),
            'data': trending
        }), 200
    
    except Exception as e:
        logger.error(f"Error fetching trending mints: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/analytics/distribution', methods=['GET'])
def get_distribution():
    """Get blockchain distribution"""
    from backend.services import AnalyticsService
    
    try:
        distribution = AnalyticsService.get_blockchain_distribution()
        
        return jsonify({
            'success': True,
            'data': distribution
        }), 200
    
    except Exception as e:
        logger.error(f"Error fetching distribution: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=config.DEBUG
    )
