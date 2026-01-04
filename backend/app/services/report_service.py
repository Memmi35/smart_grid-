"""
Report Service - Report Generation and Data Export
"""
import pandas as pd
import io
from datetime import datetime
from flask import current_app


class ReportService:
    """Service for generating reports and exporting data"""
    
    def generate_report(self, report_type, start_date=None, end_date=None,
                       system='all', features=None, include_predictions=True,
                       include_metrics=True):
        """Generate a custom report"""
        
        report = {
            'report_type': report_type,
            'generated_at': datetime.utcnow().isoformat(),
            'parameters': {
                'start_date': start_date,
                'end_date': end_date,
                'system': system
            },
            'sections': {}
        }
        
        # Add data summary
        from app.services.data_service import DataService
        data_service = DataService()
        
        report['sections']['summary'] = data_service.get_summary_statistics(
            system=system,
            start_date=start_date,
            end_date=end_date
        )
        
        # Add metrics if requested
        if include_metrics:
            from app.services.metrics_service import MetricsService
            metrics_service = MetricsService()
            
            report['sections']['metrics'] = {
                'lstm': metrics_service.get_lstm_metrics(),
                'gru': metrics_service.get_gru_metrics(),
                'comparison': metrics_service.compare_models()
            }
        
        # Add predictions if requested
        if include_predictions:
            from app.services.prediction_service import PredictionService
            prediction_service = PredictionService()
            
            report['sections']['prediction_accuracy'] = {
                'lstm': prediction_service.get_prediction_accuracy('lstm'),
                'gru': prediction_service.get_prediction_accuracy('gru')
            }
        
        return report
    
    def export_data(self, format_type, data_type, start_date=None,
                    end_date=None, system='all'):
        """Export data in various formats"""
        
        from app.services.data_service import DataService
        data_service = DataService()
        
        # Get data based on type
        if data_type == 'timeseries':
            result = data_service.get_timeseries_data(
                system=system,
                start_date=start_date,
                end_date=end_date,
                per_page=10000  # Large limit for export
            )
            df = pd.DataFrame(result['data'])
        
        elif data_type == 'metrics':
            from app.services.metrics_service import MetricsService
            metrics_service = MetricsService()
            
            lstm_metrics = metrics_service.get_lstm_metrics()
            df = pd.DataFrame(lstm_metrics['metrics'])
        
        elif data_type == 'alerts':
            from app.services.alert_service import AlertService
            alert_service = AlertService()
            
            alerts = alert_service.get_alerts(
                system=system,
                per_page=10000
            )
            df = pd.DataFrame(alerts['alerts'])
        
        else:
            df = pd.DataFrame()
        
        # Export in requested format
        if format_type == 'csv':
            return df.to_csv(index=False).encode('utf-8')
        
        elif format_type == 'excel':
            output = io.BytesIO()
            with pd.ExcelWriter(output, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='Data', index=False)
            return output.getvalue()
        
        elif format_type == 'json':
            return df.to_json(orient='records').encode('utf-8')
        
        return b''
    
    def generate_pdf_report(self, report_type, start_date=None,
                           end_date=None, system='all', charts=None):
        """Generate PDF report"""
        
        # This would require a PDF generation library like ReportLab
        # For now, return a placeholder
        
        report_content = f"""
        Smart Grid Energy Monitoring Report
        Report Type: {report_type}
        Generated: {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')}
        System: {system}
        Date Range: {start_date} to {end_date}
        
        This is a placeholder for PDF generation.
        Implement with ReportLab or similar library.
        """
        
        return report_content.encode('utf-8')
    
    def schedule_report(self, frequency, report_type, email, system='all', enabled=True):
        """Schedule automatic report generation"""
        
        # This would integrate with a task scheduler like Celery
        # For now, return a placeholder
        
        scheduled_report = {
            'id': 1,
            'frequency': frequency,
            'report_type': report_type,
            'email': email,
            'system': system,
            'enabled': enabled,
            'next_run': datetime.utcnow().isoformat(),
            'created_at': datetime.utcnow().isoformat()
        }
        
        return scheduled_report
    
    def get_report_templates(self):
        """Get available report templates"""
        
        templates = [
            {
                'id': 'daily_summary',
                'name': 'Daily Summary Report',
                'description': 'Daily energy consumption and system performance',
                'frequency': 'daily'
            },
            {
                'id': 'weekly_analysis',
                'name': 'Weekly Analysis Report',
                'description': 'Weekly trends and comparisons',
                'frequency': 'weekly'
            },
            {
                'id': 'monthly_performance',
                'name': 'Monthly Performance Report',
                'description': 'Monthly system performance and metrics',
                'frequency': 'monthly'
            },
            {
                'id': 'model_performance',
                'name': 'Model Performance Report',
                'description': 'ML model accuracy and predictions',
                'frequency': 'on-demand'
            },
            {
                'id': 'alert_summary',
                'name': 'Alert Summary Report',
                'description': 'System alerts and anomalies',
                'frequency': 'on-demand'
            }
        ]
        
        return {'templates': templates}
