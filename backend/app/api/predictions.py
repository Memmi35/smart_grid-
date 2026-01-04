"""
Prediction Routes - ML Model Predictions
"""
from flask import request, jsonify
from flask_jwt_extended import jwt_required
from app.api import api_bp
from app.services.prediction_service import PredictionService

prediction_service = PredictionService()

@api_bp.route('/predictions/predict', methods=['POST'])
@jwt_required()
def generate_prediction():
    """Generate predictions using LSTM or GRU model"""
    try:
        data = request.get_json()
        
        # Validate input
        required_fields = ['model_type', 'features', 'horizon']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        result = prediction_service.predict(
            model_type=data['model_type'],  # 'lstm' or 'gru'
            features=data['features'],
            horizon=data['horizon'],  # '15min', '1hour', '6hours', '1day', '7days'
            system=data.get('system', 'all'),
            timestamp=data.get('timestamp')
        )
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/predictions/batch', methods=['POST'])
@jwt_required()
def batch_predictions():
    """Generate batch predictions for multiple features"""
    try:
        data = request.get_json()
        
        if 'predictions' not in data or not isinstance(data['predictions'], list):
            return jsonify({'error': 'predictions array required'}), 400
        
        results = prediction_service.batch_predict(data['predictions'])
        
        return jsonify({'results': results}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/predictions/history', methods=['GET'])
@jwt_required()
def prediction_history():
    """Get prediction history"""
    try:
        system = request.args.get('system', 'all')
        model_type = request.args.get('model_type', 'all')
        start_date = request.args.get('start_date')
        end_date = request.args.get('end_date')
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 50))
        
        history = prediction_service.get_prediction_history(
            system=system,
            model_type=model_type,
            start_date=start_date,
            end_date=end_date,
            page=page,
            per_page=per_page
        )
        
        return jsonify(history), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/predictions/accuracy', methods=['GET'])
@jwt_required()
def prediction_accuracy():
    """Get prediction accuracy metrics"""
    try:
        model_type = request.args.get('model_type', 'lstm')
        feature = request.args.get('feature')
        
        accuracy = prediction_service.get_prediction_accuracy(
            model_type=model_type,
            feature=feature
        )
        
        return jsonify(accuracy), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
