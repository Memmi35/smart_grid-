"""
Feature Service - Feature Analysis and Statistics
"""
import pandas as pd
import numpy as np
from flask import current_app
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler


class FeatureService:
    """Service for feature analysis and statistics"""
    
    def __init__(self):
        self.features_cache = {}
    
    def get_features_list(self, system='all', category='all', search=''):
        """Get list of all features with filtering"""
        
        from app.services.data_service import DataService
        data_service = DataService()
        
        if data_service.df is None:
            return {'features': [], 'total': 0}
        
        # Get all feature names
        features = [col for col in data_service.df.columns if col != 'timestamp']
        
        # Filter by system
        if system != 'all':
            features = [f for f in features if system in f]
        
        # Filter by category
        if category != 'all':
            features = [f for f in features if self._get_feature_category(f) == category]
        
        # Filter by search
        if search:
            features = [f for f in features if search.lower() in f.lower()]
        
        # Group by category
        categorized_features = {}
        for feature in features:
            cat = self._get_feature_category(feature)
            if cat not in categorized_features:
                categorized_features[cat] = []
            categorized_features[cat].append(feature)
        
        return {
            'features': features,
            'total': len(features),
            'by_category': categorized_features
        }
    
    def _get_feature_category(self, feature_name):
        """Determine feature category from name"""
        feature_lower = feature_name.lower()
        
        if 'kwh' in feature_lower:
            return 'Energy (kWh)'
        elif 'kw' in feature_lower:
            return 'Power (kW)'
        elif 'kvar' in feature_lower:
            return 'Reactive Power (kvar)'
        elif 'pf' in feature_lower or 'power_factor' in feature_lower:
            return 'Power Factor'
        elif 'hz' in feature_lower or 'freq' in feature_lower:
            return 'Frequency (Hz)'
        elif 'current' in feature_lower or '_a' in feature_lower:
            return 'Current (A)'
        elif 'voltage' in feature_lower or '_v' in feature_lower:
            return 'Voltage (V)'
        else:
            return 'Other'
    
    def get_feature_statistics(self, feature_name):
        """Get detailed statistics for a specific feature"""
        
        from app.services.data_service import DataService
        data_service = DataService()
        
        if data_service.df is None or feature_name not in data_service.df.columns:
            return {'error': 'Feature not found'}
        
        feature_data = data_service.df[feature_name].dropna()
        
        statistics = {
            'feature': feature_name,
            'category': self._get_feature_category(feature_name),
            'count': int(len(feature_data)),
            'mean': float(feature_data.mean()),
            'median': float(feature_data.median()),
            'std': float(feature_data.std()),
            'min': float(feature_data.min()),
            'max': float(feature_data.max()),
            'q25': float(feature_data.quantile(0.25)),
            'q75': float(feature_data.quantile(0.75)),
            'skewness': float(feature_data.skew()),
            'kurtosis': float(feature_data.kurtosis()),
            'missing_count': int(data_service.df[feature_name].isnull().sum()),
            'missing_percentage': float((data_service.df[feature_name].isnull().sum() / len(data_service.df)) * 100)
        }
        
        return statistics
    
    def get_correlation_matrix(self, features=None, method='pearson'):
        """Get correlation matrix for features"""
        
        from app.services.data_service import DataService
        data_service = DataService()
        
        if data_service.df is None:
            return {'correlations': {}}
        
        # Select features
        if features and len(features) > 0:
            available_features = [f for f in features if f in data_service.df.columns]
            df = data_service.df[available_features]
        else:
            df = data_service.df.select_dtypes(include=[np.number])
        
        # Calculate correlation matrix
        corr_matrix = df.corr(method=method)
        
        # Convert to dictionary format
        correlations = {}
        for col in corr_matrix.columns:
            correlations[col] = corr_matrix[col].to_dict()
        
        return {
            'correlations': correlations,
            'features': list(corr_matrix.columns),
            'method': method
        }
    
    def get_feature_distribution(self, feature_name, bins=50):
        """Get feature distribution data for histogram"""
        
        from app.services.data_service import DataService
        data_service = DataService()
        
        if data_service.df is None or feature_name not in data_service.df.columns:
            return {'error': 'Feature not found'}
        
        feature_data = data_service.df[feature_name].dropna()
        
        # Calculate histogram
        counts, bin_edges = np.histogram(feature_data, bins=bins)
        
        # Prepare bin centers
        bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2
        
        distribution = {
            'feature': feature_name,
            'bins': bin_centers.tolist(),
            'counts': counts.tolist(),
            'total_count': int(len(feature_data))
        }
        
        return distribution
    
    def perform_pca_analysis(self, n_components=2, features=None):
        """Perform PCA analysis for dimensionality reduction"""
        
        from app.services.data_service import DataService
        data_service = DataService()
        
        if data_service.df is None:
            return {'error': 'No data available'}
        
        # Select features
        if features and len(features) > 0:
            available_features = [f for f in features if f in data_service.df.columns]
            df = data_service.df[available_features]
        else:
            df = data_service.df.select_dtypes(include=[np.number])
        
        # Handle missing values
        df = df.dropna()
        
        if len(df) == 0:
            return {'error': 'No data after removing NaN values'}
        
        # Standardize data
        scaler = StandardScaler()
        scaled_data = scaler.fit_transform(df)
        
        # Perform PCA
        pca = PCA(n_components=n_components)
        pca_result = pca.fit_transform(scaled_data)
        
        # Prepare response
        pca_data = {
            'n_components': n_components,
            'explained_variance': pca.explained_variance_ratio_.tolist(),
            'cumulative_variance': np.cumsum(pca.explained_variance_ratio_).tolist(),
            'components': pca_result.tolist(),
            'feature_names': list(df.columns)
        }
        
        return pca_data
    
    def get_feature_categories(self):
        """Get feature categories with counts"""
        
        from app.services.data_service import DataService
        data_service = DataService()
        
        if data_service.df is None:
            return {'categories': {}}
        
        features = [col for col in data_service.df.columns if col != 'timestamp']
        
        categories = {}
        for feature in features:
            cat = self._get_feature_category(feature)
            if cat not in categories:
                categories[cat] = 0
            categories[cat] += 1
        
        return {
            'categories': categories,
            'total_features': len(features)
        }
