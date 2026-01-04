"""
Time Series Data Model
"""
from app import db
from datetime import datetime

class TimeSeriesData(db.Model):
    __tablename__ = 'timeseries_data'
    
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, nullable=False, index=True)
    system = db.Column(db.String(50), nullable=False, index=True)  # TOUR_A, TOUR_C
    feature_name = db.Column(db.String(200), nullable=False, index=True)
    value = db.Column(db.Float, nullable=False)
    unit = db.Column(db.String(20))
    quality_flag = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    __table_args__ = (
        db.Index('idx_timestamp_system', 'timestamp', 'system'),
        db.Index('idx_timestamp_feature', 'timestamp', 'feature_name'),
    )
    
    def to_dict(self):
        """Convert model to dictionary"""
        return {
            'id': self.id,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None,
            'system': self.system,
            'feature_name': self.feature_name,
            'value': self.value,
            'unit': self.unit,
            'quality_flag': self.quality_flag
        }
    
    def __repr__(self):
        return f'<TimeSeriesData {self.feature_name} at {self.timestamp}>'


class PredictionHistory(db.Model):
    __tablename__ = 'prediction_history'
    
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, nullable=False, index=True)
    prediction_timestamp = db.Column(db.DateTime, nullable=False)
    model_type = db.Column(db.String(20), nullable=False)  # lstm, gru
    system = db.Column(db.String(50), nullable=False)
    feature_name = db.Column(db.String(200), nullable=False)
    predicted_value = db.Column(db.Float, nullable=False)
    actual_value = db.Column(db.Float)
    confidence_lower = db.Column(db.Float)
    confidence_upper = db.Column(db.Float)
    horizon = db.Column(db.String(20))  # 15min, 1hour, etc.
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    
    def to_dict(self):
        """Convert model to dictionary"""
        return {
            'id': self.id,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None,
            'prediction_timestamp': self.prediction_timestamp.isoformat() if self.prediction_timestamp else None,
            'model_type': self.model_type,
            'system': self.system,
            'feature_name': self.feature_name,
            'predicted_value': self.predicted_value,
            'actual_value': self.actual_value,
            'confidence_lower': self.confidence_lower,
            'confidence_upper': self.confidence_upper,
            'horizon': self.horizon
        }
    
    def __repr__(self):
        return f'<Prediction {self.model_type} - {self.feature_name}>'
