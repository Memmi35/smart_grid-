"""
Alerts Routes - System Health and Alert Management
"""
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.api import api_bp
from app.services.alert_service import AlertService
from app.models.alert import Alert
from app import db

alert_service = AlertService()

@api_bp.route('/alerts', methods=['GET'])
@jwt_required()
def get_alerts():
    """Get system alerts"""
    try:
        status = request.args.get('status', 'all')  # active, acknowledged, resolved, all
        severity = request.args.get('severity', 'all')  # info, warning, critical, all
        system = request.args.get('system', 'all')
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 50))
        
        alerts = alert_service.get_alerts(
            status=status,
            severity=severity,
            system=system,
            page=page,
            per_page=per_page
        )
        
        return jsonify(alerts), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/alerts', methods=['POST'])
@jwt_required()
def create_alert_rule():
    """Create a new alert rule"""
    try:
        data = request.get_json()
        user_id = get_jwt_identity()
        
        # Validate input
        required_fields = ['name', 'condition', 'threshold', 'severity']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        alert_rule = alert_service.create_alert_rule(
            name=data['name'],
            condition=data['condition'],
            threshold=data['threshold'],
            severity=data['severity'],
            feature=data.get('feature'),
            system=data.get('system', 'all'),
            enabled=data.get('enabled', True),
            created_by=user_id
        )
        
        return jsonify(alert_rule), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/alerts/<int:alert_id>', methods=['PUT'])
@jwt_required()
def update_alert(alert_id):
    """Update an existing alert"""
    try:
        data = request.get_json()
        user_id = get_jwt_identity()
        
        updated_alert = alert_service.update_alert(
            alert_id=alert_id,
            data=data,
            user_id=user_id
        )
        
        if not updated_alert:
            return jsonify({'error': 'Alert not found'}), 404
        
        return jsonify(updated_alert), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/alerts/<int:alert_id>', methods=['DELETE'])
@jwt_required()
def delete_alert(alert_id):
    """Delete an alert rule"""
    try:
        success = alert_service.delete_alert(alert_id)
        
        if not success:
            return jsonify({'error': 'Alert not found'}), 404
        
        return jsonify({'message': 'Alert deleted successfully'}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/alerts/<int:alert_id>/acknowledge', methods=['POST'])
@jwt_required()
def acknowledge_alert(alert_id):
    """Acknowledge an alert"""
    try:
        user_id = get_jwt_identity()
        
        result = alert_service.acknowledge_alert(alert_id, user_id)
        
        if not result:
            return jsonify({'error': 'Alert not found'}), 404
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/alerts/check', methods=['POST'])
@jwt_required()
def check_alerts():
    """Manually trigger alert checking"""
    try:
        triggered_alerts = alert_service.check_alert_conditions()
        
        return jsonify({
            'message': 'Alert check completed',
            'triggered_alerts': len(triggered_alerts),
            'alerts': triggered_alerts
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/alerts/summary', methods=['GET'])
@jwt_required()
def get_alert_summary():
    """Get alert summary statistics"""
    try:
        summary = alert_service.get_alert_summary()
        return jsonify(summary), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
