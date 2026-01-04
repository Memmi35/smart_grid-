"""
Reports Routes - Report Generation and Data Export
"""
from flask import request, jsonify, send_file
from flask_jwt_extended import jwt_required
from app.api import api_bp
from app.services.report_service import ReportService
import io

report_service = ReportService()

@api_bp.route('/reports/generate', methods=['POST'])
@jwt_required()
def generate_report():
    """Generate a custom report"""
    try:
        data = request.get_json()
        
        # Validate input
        if 'report_type' not in data:
            return jsonify({'error': 'report_type required'}), 400
        
        report = report_service.generate_report(
            report_type=data['report_type'],  # daily, weekly, monthly, custom
            start_date=data.get('start_date'),
            end_date=data.get('end_date'),
            system=data.get('system', 'all'),
            features=data.get('features', []),
            include_predictions=data.get('include_predictions', True),
            include_metrics=data.get('include_metrics', True)
        )
        
        return jsonify(report), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/reports/export', methods=['GET'])
@jwt_required()
def export_data():
    """Export data in various formats"""
    try:
        format_type = request.args.get('format', 'csv')  # csv, excel, json
        data_type = request.args.get('type', 'timeseries')  # timeseries, metrics, alerts
        start_date = request.args.get('start_date')
        end_date = request.args.get('end_date')
        system = request.args.get('system', 'all')
        
        file_data = report_service.export_data(
            format_type=format_type,
            data_type=data_type,
            start_date=start_date,
            end_date=end_date,
            system=system
        )
        
        # Determine MIME type
        mime_types = {
            'csv': 'text/csv',
            'excel': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            'json': 'application/json'
        }
        
        return send_file(
            io.BytesIO(file_data),
            mimetype=mime_types.get(format_type, 'application/octet-stream'),
            as_attachment=True,
            download_name=f'smartgrid_export_{data_type}.{format_type}'
        )
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/reports/pdf', methods=['POST'])
@jwt_required()
def generate_pdf_report():
    """Generate PDF report"""
    try:
        data = request.get_json()
        
        pdf_data = report_service.generate_pdf_report(
            report_type=data.get('report_type', 'summary'),
            start_date=data.get('start_date'),
            end_date=data.get('end_date'),
            system=data.get('system', 'all'),
            charts=data.get('charts', [])
        )
        
        return send_file(
            io.BytesIO(pdf_data),
            mimetype='application/pdf',
            as_attachment=True,
            download_name='smartgrid_report.pdf'
        )
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/reports/schedule', methods=['POST'])
@jwt_required()
def schedule_report():
    """Schedule automatic report generation"""
    try:
        data = request.get_json()
        
        # Validate input
        required_fields = ['frequency', 'report_type', 'email']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        scheduled_report = report_service.schedule_report(
            frequency=data['frequency'],  # daily, weekly, monthly
            report_type=data['report_type'],
            email=data['email'],
            system=data.get('system', 'all'),
            enabled=data.get('enabled', True)
        )
        
        return jsonify(scheduled_report), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/reports/templates', methods=['GET'])
@jwt_required()
def get_report_templates():
    """Get available report templates"""
    try:
        templates = report_service.get_report_templates()
        return jsonify(templates), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
