"""
API Blueprint - Main API Routes
"""
from flask import Blueprint

api_bp = Blueprint('api', __name__)

# Import routes to register them with the blueprint
from app.api import auth, data, predictions, metrics, features, alerts, reports

@api_bp.route('/docs')
def api_docs():
    """API documentation endpoint"""
    return {
        'message': 'API Documentation',
        'endpoints': {
            'auth': {
                'POST /api/auth/login': 'User login',
                'POST /api/auth/register': 'User registration',
                'POST /api/auth/refresh': 'Refresh access token',
                'GET /api/auth/me': 'Get current user info'
            },
            'data': {
                'GET /api/data/timeseries': 'Get time-series data',
                'GET /api/data/summary': 'Get data summary statistics',
                'POST /api/data/upload': 'Upload new data file',
                'GET /api/data/quality': 'Get data quality metrics'
            },
            'predictions': {
                'POST /api/predictions/predict': 'Generate predictions',
                'GET /api/predictions/history': 'Get prediction history',
                'POST /api/predictions/batch': 'Batch predictions'
            },
            'metrics': {
                'GET /api/metrics/lstm': 'Get LSTM model metrics',
                'GET /api/metrics/gru': 'Get GRU model metrics',
                'GET /api/metrics/comparison': 'Compare model performance'
            },
            'features': {
                'GET /api/features': 'List all features',
                'GET /api/features/<feature_name>': 'Get feature details',
                'GET /api/features/correlations': 'Get correlation matrix'
            },
            'alerts': {
                'GET /api/alerts': 'Get system alerts',
                'POST /api/alerts': 'Create new alert rule',
                'PUT /api/alerts/<id>': 'Update alert rule',
                'DELETE /api/alerts/<id>': 'Delete alert rule'
            },
            'reports': {
                'GET /api/reports/generate': 'Generate report',
                'GET /api/reports/export': 'Export data'
            }
        }
    }
