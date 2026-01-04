"""
Data Routes - Time Series Data Endpoints
"""
from flask import request, jsonify
from flask_jwt_extended import jwt_required
from app.api import api_bp
from app.services.data_service import DataService
from datetime import datetime

data_service = DataService()

@api_bp.route('/data/timeseries', methods=['GET'])
@jwt_required()
def get_timeseries():
    """Get time-series data with filtering"""
    try:
        # Parse query parameters
        system = request.args.get('system', 'all')  # TOUR_A, TOUR_C, or all
        start_date = request.args.get('start_date')
        end_date = request.args.get('end_date')
        features = request.args.getlist('features')
        interval = request.args.get('interval', '15min')  # 15min, 1hour, 1day
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 100))
        
        # Get data
        result = data_service.get_timeseries_data(
            system=system,
            start_date=start_date,
            end_date=end_date,
            features=features,
            interval=interval,
            page=page,
            per_page=per_page
        )
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/data/summary', methods=['GET'])
@jwt_required()
def get_summary():
    """Get data summary statistics"""
    try:
        system = request.args.get('system', 'all')
        start_date = request.args.get('start_date')
        end_date = request.args.get('end_date')
        
        summary = data_service.get_summary_statistics(
            system=system,
            start_date=start_date,
            end_date=end_date
        )
        
        return jsonify(summary), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/data/quality', methods=['GET'])
@jwt_required()
def get_data_quality():
    """Get data quality metrics"""
    try:
        quality_metrics = data_service.get_data_quality_metrics()
        return jsonify(quality_metrics), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/data/upload', methods=['POST'])
@jwt_required()
def upload_data():
    """Upload new data file"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not file.filename.endswith('.csv'):
            return jsonify({'error': 'Only CSV files are allowed'}), 400
        
        result = data_service.upload_and_process_data(file)
        
        return jsonify(result), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/data/latest', methods=['GET'])
@jwt_required()
def get_latest_data():
    """Get latest data points"""
    try:
        system = request.args.get('system', 'all')
        limit = int(request.args.get('limit', 10))
        
        latest_data = data_service.get_latest_data(system=system, limit=limit)
        
        return jsonify(latest_data), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
