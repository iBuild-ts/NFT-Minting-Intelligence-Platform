"""API endpoints"""

from flask import Blueprint

# Create blueprints
mints_bp = Blueprint('mints', __name__, url_prefix='/api/mints')
alerts_bp = Blueprint('alerts', __name__, url_prefix='/api/alerts')
analytics_bp = Blueprint('analytics', __name__, url_prefix='/api/analytics')
users_bp = Blueprint('users', __name__, url_prefix='/api/users')
auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

__all__ = [
    'mints_bp',
    'alerts_bp',
    'analytics_bp',
    'users_bp',
    'auth_bp',
]
