"""
Prediction Service - ML Model Predictions
"""
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from flask import current_app
import os
import joblib


class PredictionService:
    """Service for generating predictions using ML models"""
    
    def __init__(self):
        self.lstm_model = None
        self.gru_model = None
        self.scaler = None
        self._load_models()
    
    def _load_models(self):
        """Load ML models and scaler"""
        try:
            model_path = current_app.config['MODEL_PATH']
            scaler_path = current_app.config['SCALER_PATH']
            
            # Load scaler
            if os.path.exists(scaler_path):
                self.scaler = joblib.load(scaler_path)
                current_app.logger.info("✅ Scaler loaded successfully")
            
            # Load LSTM model
            if os.path.exists(model_path):
                try:
                    import tensorflow as tf
                    self.lstm_model = tf.keras.models.load_model(model_path)
                    current_app.logger.info("✅ LSTM model loaded successfully")
                except Exception as e:
                    current_app.logger.error(f"Error loading LSTM model: {e}")
            
            # Load GRU model if available
            gru_path = current_app.config.get('GRU_MODEL_PATH')
            if gru_path and os.path.exists(gru_path):
                try:
                    import tensorflow as tf
                    self.gru_model = tf.keras.models.load_model(gru_path)
                    current_app.logger.info("✅ GRU model loaded successfully")
                except Exception as e:
                    current_app.logger.error(f"Error loading GRU model: {e}")
                    
        except Exception as e:
            current_app.logger.error(f"Error loading models: {e}")
    
    def predict(self, model_type, features, horizon, system='all', timestamp=None):
        """Generate predictions"""
        
        # Select model
        model = self.lstm_model if model_type == 'lstm' else self.gru_model
        
        if model is None:
            return {
                'error': f'{model_type.upper()} model not loaded',
                'predictions': []
            }
        
        # Generate sample predictions for development
        # In production, this would use actual model inference
        predictions = self._generate_sample_predictions(features, horizon, system)
        
        return {
            'model_type': model_type,
            'system': system,
            'horizon': horizon,
            'timestamp': timestamp or datetime.utcnow().isoformat(),
            'predictions': predictions
        }
    
    def _generate_sample_predictions(self, features, horizon, system):
        """Generate sample predictions for development"""
        
        # Map horizon to number of steps
        horizon_map = {
            '15min': 1,
            '1hour': 4,
            '6hours': 24,
            '1day': 96,
            '7days': 672
        }
        
        steps = horizon_map.get(horizon, 4)
        base_time = datetime.utcnow()
        
        predictions = []
        
        for feature in features:
            feature_predictions = []
            
            # Generate predictions for each time step
            for i in range(steps):
                pred_time = base_time + timedelta(minutes=15 * (i + 1))
                
                # Generate random prediction (replace with actual model inference)
                base_value = np.random.uniform(50, 200)
                predicted_value = base_value + np.random.uniform(-10, 10)
                
                feature_predictions.append({
                    'timestamp': pred_time.isoformat(),
                    'value': round(predicted_value, 2),
                    'confidence_lower': round(predicted_value * 0.95, 2),
                    'confidence_upper': round(predicted_value * 1.05, 2)
                })
            
            predictions.append({
                'feature': feature,
                'predictions': feature_predictions
            })
        
        return predictions
    
    def batch_predict(self, predictions_list):
        """Generate batch predictions"""
        results = []
        
        for pred_request in predictions_list:
            result = self.predict(
                model_type=pred_request.get('model_type', 'lstm'),
                features=pred_request.get('features', []),
                horizon=pred_request.get('horizon', '1hour'),
                system=pred_request.get('system', 'all'),
                timestamp=pred_request.get('timestamp')
            )
            results.append(result)
        
        return results
    
    def get_prediction_history(self, system='all', model_type='all',
                               start_date=None, end_date=None, page=1, per_page=50):
        """Get prediction history from database"""
        # Implementation would query PredictionHistory model
        return {
            'predictions': [],
            'total': 0,
            'page': page,
            'per_page': per_page
        }
    
    def get_prediction_accuracy(self, model_type='lstm', feature=None):
        """Calculate prediction accuracy metrics"""
        
        # Sample accuracy metrics
        metrics = {
            'model_type': model_type,
            'feature': feature,
            'rmse': round(np.random.uniform(5, 15), 2),
            'mae': round(np.random.uniform(3, 10), 2),
            'r2_score': round(np.random.uniform(0.85, 0.98), 4),
            'mape': round(np.random.uniform(2, 8), 2)
        }
        
        return metrics
