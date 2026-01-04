"""
Metrics Routes - Model Performance Metrics
"""
from flask import request, jsonify
from flask_jwt_extended import jwt_required
from app.api import api_bp
from app.services.metrics_service import MetricsService

metrics_service = MetricsService()

@api_bp.route('/metrics/lstm', methods=['GET'])
@jwt_required()
def get_lstm_metrics():
    """Get LSTM model performance metrics"""
    try:
        feature = request.args.get('feature')
        sort_by = request.args.get('sort_by', 'feature')
        order = request.args.get('order', 'asc')
        
        metrics = metrics_service.get_lstm_metrics(
            feature=feature,
            sort_by=sort_by,
            order=order
        )
        
        return jsonify(metrics), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/metrics/gru', methods=['GET'])
@jwt_required()
def get_gru_metrics():
    """Get GRU model performance metrics"""
    try:
        feature = request.args.get('feature')
        sort_by = request.args.get('sort_by', 'feature')
        order = request.args.get('order', 'asc')
        
        metrics = metrics_service.get_gru_metrics(
            feature=feature,
            sort_by=sort_by,
            order=order
        )
        
        return jsonify(metrics), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/metrics/comparison', methods=['GET'])
@jwt_required()
def compare_metrics():
    """Compare LSTM and GRU model performance"""
    try:
        feature = request.args.get('feature')
        metric_type = request.args.get('metric', 'all')  # rmse, mae, r2, all
        
        comparison = metrics_service.compare_models(
            feature=feature,
            metric_type=metric_type
        )
        
        return jsonify(comparison), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/metrics/summary', methods=['GET'])
@jwt_required()
def get_metrics_summary():
    """Get overall model performance summary"""
    try:
        summary = metrics_service.get_summary()
        return jsonify(summary), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/metrics/best-worst', methods=['GET'])
@jwt_required()
def get_best_worst_features():
    """Get best and worst performing features"""
    try:
        model_type = request.args.get('model_type', 'lstm')
        limit = int(request.args.get('limit', 10))
        metric = request.args.get('metric', 'rmse')
        
        result = metrics_service.get_best_worst_features(
            model_type=model_type,
            limit=limit,
            metric=metric
        )
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
