"""
Alert Service - Alert Management and Monitoring
"""
from datetime import datetime
from app.models.alert import Alert, AlertHistory
from app import db
from flask import current_app


class AlertService:
    """Service for managing alerts and monitoring"""
    
    def get_alerts(self, status='all', severity='all', system='all', page=1, per_page=50):
        """Get alerts with filtering"""
        
        query = Alert.query
        
        # Filter by status
        if status != 'all':
            query = query.filter_by(status=status)
        
        # Filter by severity
        if severity != 'all':
            query = query.filter_by(severity=severity)
        
        # Filter by system
        if system != 'all':
            query = query.filter_by(system=system)
        
        # Order by triggered_at descending
        query = query.order_by(Alert.triggered_at.desc())
        
        # Paginate
        paginated_alerts = query.paginate(page=page, per_page=per_page, error_out=False)
        
        return {
            'alerts': [alert.to_dict() for alert in paginated_alerts.items],
            'total': paginated_alerts.total,
            'page': page,
            'per_page': per_page,
            'total_pages': paginated_alerts.pages
        }
    
    def create_alert_rule(self, name, condition, threshold, severity,
                         feature=None, system='all', enabled=True, created_by=None):
        """Create a new alert rule"""
        
        alert = Alert(
            name=name,
            condition=condition,
            threshold=threshold,
            severity=severity,
            feature=feature,
            system=system,
            enabled=enabled,
            created_by=created_by
        )
        
        db.session.add(alert)
        db.session.commit()
        
        return alert.to_dict()
    
    def update_alert(self, alert_id, data, user_id):
        """Update an existing alert"""
        
        alert = Alert.query.get(alert_id)
        
        if not alert:
            return None
        
        # Update fields
        for key, value in data.items():
            if hasattr(alert, key):
                setattr(alert, key, value)
        
        db.session.commit()
        
        return alert.to_dict()
    
    def delete_alert(self, alert_id):
        """Delete an alert rule"""
        
        alert = Alert.query.get(alert_id)
        
        if not alert:
            return False
        
        db.session.delete(alert)
        db.session.commit()
        
        return True
    
    def acknowledge_alert(self, alert_id, user_id):
        """Acknowledge an alert"""
        
        alert = Alert.query.get(alert_id)
        
        if not alert:
            return None
        
        alert.status = 'acknowledged'
        alert.acknowledged_at = datetime.utcnow()
        alert.acknowledged_by = user_id
        
        db.session.commit()
        
        return alert.to_dict()
    
    def check_alert_conditions(self):
        """Check alert conditions and trigger alerts"""
        
        from app.services.data_service import DataService
        data_service = DataService()
        
        triggered_alerts = []
        
        # Get all enabled alert rules
        alert_rules = Alert.query.filter_by(enabled=True).all()
        
        for rule in alert_rules:
            # Get latest data for the feature
            if rule.feature:
                try:
                    latest_data = data_service.get_latest_data(
                        system=rule.system,
                        limit=1
                    )
                    
                    if latest_data['data'] and len(latest_data['data']) > 0:
                        latest_value = latest_data['data'][0].get(rule.feature)
                        
                        if latest_value is not None:
                            # Check condition
                            triggered = self._evaluate_condition(
                                latest_value,
                                rule.condition,
                                rule.threshold
                            )
                            
                            if triggered:
                                # Update alert
                                rule.status = 'active'
                                rule.triggered_at = datetime.utcnow()
                                
                                # Add to history
                                history = AlertHistory(
                                    alert_id=rule.id,
                                    triggered_value=latest_value,
                                    message=f"{rule.name} triggered: {rule.feature} = {latest_value}"
                                )
                                db.session.add(history)
                                
                                triggered_alerts.append(rule.to_dict())
                
                except Exception as e:
                    current_app.logger.error(f"Error checking alert {rule.id}: {e}")
                    continue
        
        db.session.commit()
        
        return triggered_alerts
    
    def _evaluate_condition(self, value, condition, threshold):
        """Evaluate alert condition"""
        
        if condition == 'greater_than':
            return value > threshold
        elif condition == 'less_than':
            return value < threshold
        elif condition == 'equal_to':
            return value == threshold
        elif condition == 'not_equal_to':
            return value != threshold
        elif condition == 'greater_or_equal':
            return value >= threshold
        elif condition == 'less_or_equal':
            return value <= threshold
        
        return False
    
    def get_alert_summary(self):
        """Get alert summary statistics"""
        
        total_alerts = Alert.query.count()
        active_alerts = Alert.query.filter_by(status='active').count()
        critical_alerts = Alert.query.filter_by(severity='critical', status='active').count()
        
        return {
            'total_alerts': total_alerts,
            'active_alerts': active_alerts,
            'acknowledged_alerts': Alert.query.filter_by(status='acknowledged').count(),
            'resolved_alerts': Alert.query.filter_by(status='resolved').count(),
            'critical_alerts': critical_alerts,
            'warning_alerts': Alert.query.filter_by(severity='warning', status='active').count(),
            'info_alerts': Alert.query.filter_by(severity='info', status='active').count()
        }
