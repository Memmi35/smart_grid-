"""
Alert Model
"""
from app import db
from datetime import datetime

class Alert(db.Model):
    __tablename__ = 'alerts'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    condition = db.Column(db.String(100), nullable=False)  # threshold, anomaly, pattern
    threshold = db.Column(db.Float)
    feature = db.Column(db.String(200))
    system = db.Column(db.String(50), default='all')  # TOUR_A, TOUR_C, all
    severity = db.Column(db.String(20), nullable=False)  # info, warning, critical
    status = db.Column(db.String(20), default='active')  # active, acknowledged, resolved
    enabled = db.Column(db.Boolean, default=True)
    triggered_at = db.Column(db.DateTime)
    acknowledged_at = db.Column(db.DateTime)
    acknowledged_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    
    def to_dict(self):
        """Convert model to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'condition': self.condition,
            'threshold': self.threshold,
            'feature': self.feature,
            'system': self.system,
            'severity': self.severity,
            'status': self.status,
            'enabled': self.enabled,
            'triggered_at': self.triggered_at.isoformat() if self.triggered_at else None,
            'acknowledged_at': self.acknowledged_at.isoformat() if self.acknowledged_at else None,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def __repr__(self):
        return f'<Alert {self.name} - {self.severity}>'


class AlertHistory(db.Model):
    __tablename__ = 'alert_history'
    
    id = db.Column(db.Integer, primary_key=True)
    alert_id = db.Column(db.Integer, db.ForeignKey('alerts.id'))
    triggered_value = db.Column(db.Float)
    message = db.Column(db.Text)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'alert_id': self.alert_id,
            'triggered_value': self.triggered_value,
            'message': self.message,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None
        }
