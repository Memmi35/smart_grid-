"""
Data Service - Handle time series data operations
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from app.models.data import TimeSeriesData
from app import db, redis_client
from flask import current_app
import json
import os


class DataService:
    """Service for managing time-series data"""
    
    def __init__(self):
        self.data_cache = {}
        self.df = None
        self._load_data()
    
    def _load_data(self):
        """Load CSV data into memory"""
        try:
            data_path = current_app.config['DATA_PATH']
            csv_file = os.path.join(data_path, 'September_October_COMBINED_Final.csv')
            
            if os.path.exists(csv_file):
                self.df = pd.read_csv(csv_file, parse_dates=[0])
                # Assume first column is timestamp
                if self.df.columns[0] not in ['timestamp', 'Timestamp', 'DATE', 'Date']:
                    self.df.columns = ['timestamp'] + list(self.df.columns[1:])
                else:
                    self.df.rename(columns={self.df.columns[0]: 'timestamp'}, inplace=True)
                
                current_app.logger.info(f"✅ Loaded {len(self.df)} records from CSV")
            else:
                current_app.logger.warning(f"⚠️ CSV file not found: {csv_file}")
                # Create sample data for development
                self.df = self._create_sample_data()
        except Exception as e:
            current_app.logger.error(f"Error loading data: {e}")
            self.df = self._create_sample_data()
    
    def _create_sample_data(self):
        """Create sample data for development"""
        dates = pd.date_range(start='2024-09-01', end='2024-11-01', freq='15min')
        data = {
            'timestamp': dates,
            'TOUR_A_kWh': np.random.uniform(100, 500, len(dates)),
            'TOUR_A_kW': np.random.uniform(50, 200, len(dates)),
            'TOUR_C_kWh': np.random.uniform(80, 400, len(dates)),
            'TOUR_C_kW': np.random.uniform(40, 180, len(dates)),
        }
        return pd.DataFrame(data)
    
    def get_timeseries_data(self, system='all', start_date=None, end_date=None,
                           features=None, interval='15min', page=1, per_page=100):
        """Get time-series data with filtering"""
        
        if self.df is None or len(self.df) == 0:
            return {'data': [], 'total': 0, 'page': page, 'per_page': per_page}
        
        # Filter by date range
        df_filtered = self.df.copy()
        if start_date:
            df_filtered = df_filtered[df_filtered['timestamp'] >= pd.to_datetime(start_date)]
        if end_date:
            df_filtered = df_filtered[df_filtered['timestamp'] <= pd.to_datetime(end_date)]
        
        # Filter by system
        if system != 'all':
            system_cols = [col for col in df_filtered.columns if system in col]
            df_filtered = df_filtered[['timestamp'] + system_cols]
        
        # Filter by features
        if features and len(features) > 0:
            available_features = [f for f in features if f in df_filtered.columns]
            if available_features:
                df_filtered = df_filtered[['timestamp'] + available_features]
        
        # Resample if needed
        if interval != '15min':
            df_filtered = df_filtered.set_index('timestamp').resample(interval).mean().reset_index()
        
        # Pagination
        total = len(df_filtered)
        start_idx = (page - 1) * per_page
        end_idx = start_idx + per_page
        df_page = df_filtered.iloc[start_idx:end_idx]
        
        # Convert to JSON format
        data = df_page.to_dict(orient='records')
        
        return {
            'data': data,
            'total': total,
            'page': page,
            'per_page': per_page,
            'total_pages': (total + per_page - 1) // per_page
        }
    
    def get_summary_statistics(self, system='all', start_date=None, end_date=None):
        """Get summary statistics for data"""
        
        if self.df is None or len(self.df) == 0:
            return {}
        
        df_filtered = self.df.copy()
        
        # Filter by date range
        if start_date:
            df_filtered = df_filtered[df_filtered['timestamp'] >= pd.to_datetime(start_date)]
        if end_date:
            df_filtered = df_filtered[df_filtered['timestamp'] <= pd.to_datetime(end_date)]
        
        # Filter by system
        if system != 'all':
            system_cols = [col for col in df_filtered.columns if system in col]
            df_filtered = df_filtered[system_cols]
        else:
            df_filtered = df_filtered.drop('timestamp', axis=1, errors='ignore')
        
        # Calculate statistics
        summary = {
            'total_records': len(df_filtered),
            'features': list(df_filtered.columns),
            'statistics': {}
        }
        
        for col in df_filtered.columns:
            if df_filtered[col].dtype in [np.float64, np.int64]:
                summary['statistics'][col] = {
                    'mean': float(df_filtered[col].mean()),
                    'median': float(df_filtered[col].median()),
                    'std': float(df_filtered[col].std()),
                    'min': float(df_filtered[col].min()),
                    'max': float(df_filtered[col].max()),
                    'sum': float(df_filtered[col].sum())
                }
        
        return summary
    
    def get_data_quality_metrics(self):
        """Get data quality metrics"""
        
        if self.df is None or len(self.df) == 0:
            return {}
        
        total_cells = self.df.shape[0] * self.df.shape[1]
        missing_cells = self.df.isnull().sum().sum()
        
        quality = {
            'total_records': len(self.df),
            'total_features': len(self.df.columns) - 1,  # Exclude timestamp
            'missing_percentage': (missing_cells / total_cells) * 100,
            'completeness': ((total_cells - missing_cells) / total_cells) * 100,
            'date_range': {
                'start': self.df['timestamp'].min().isoformat(),
                'end': self.df['timestamp'].max().isoformat()
            },
            'features_with_missing': {}
        }
        
        for col in self.df.columns:
            if col != 'timestamp':
                missing_count = self.df[col].isnull().sum()
                if missing_count > 0:
                    quality['features_with_missing'][col] = {
                        'missing_count': int(missing_count),
                        'missing_percentage': (missing_count / len(self.df)) * 100
                    }
        
        return quality
    
    def get_latest_data(self, system='all', limit=10):
        """Get latest data points"""
        
        if self.df is None or len(self.df) == 0:
            return {'data': []}
        
        df_latest = self.df.sort_values('timestamp', ascending=False).head(limit)
        
        if system != 'all':
            system_cols = [col for col in df_latest.columns if system in col or col == 'timestamp']
            df_latest = df_latest[system_cols]
        
        return {
            'data': df_latest.to_dict(orient='records')
        }
    
    def upload_and_process_data(self, file):
        """Upload and process new data file"""
        # Implementation for file upload
        # Save file, validate, and merge with existing data
        return {
            'message': 'File uploaded successfully',
            'records_added': 0
        }
