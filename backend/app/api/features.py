"""
Features Routes - Feature Analysis Endpoints
"""
from flask import request, jsonify
from flask_jwt_extended import jwt_required
from app.api import api_bp
from app.services.feature_service import FeatureService

feature_service = FeatureService()

@api_bp.route('/features', methods=['GET'])
@jwt_required()
def list_features():
    """List all available features"""
    try:
        system = request.args.get('system', 'all')
        category = request.args.get('category', 'all')
        search = request.args.get('search', '')
        
        features = feature_service.get_features_list(
            system=system,
            category=category,
            search=search
        )
        
        return jsonify(features), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/features/<feature_name>', methods=['GET'])
@jwt_required()
def get_feature_details(feature_name):
    """Get detailed statistics for a specific feature"""
    try:
        details = feature_service.get_feature_statistics(feature_name)
        return jsonify(details), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/features/correlations', methods=['GET'])
@jwt_required()
def get_correlations():
    """Get correlation matrix for features"""
    try:
        features = request.args.getlist('features')
        method = request.args.get('method', 'pearson')  # pearson, spearman, kendall
        
        correlations = feature_service.get_correlation_matrix(
            features=features,
            method=method
        )
        
        return jsonify(correlations), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/features/distribution', methods=['GET'])
@jwt_required()
def get_distribution():
    """Get feature distribution data for histogram"""
    try:
        feature_name = request.args.get('feature')
        bins = int(request.args.get('bins', 50))
        
        if not feature_name:
            return jsonify({'error': 'feature parameter required'}), 400
        
        distribution = feature_service.get_feature_distribution(
            feature_name=feature_name,
            bins=bins
        )
        
        return jsonify(distribution), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/features/pca', methods=['GET'])
@jwt_required()
def get_pca_analysis():
    """Get PCA analysis for dimensionality reduction"""
    try:
        n_components = int(request.args.get('n_components', 2))
        features = request.args.getlist('features')
        
        pca_result = feature_service.perform_pca_analysis(
            n_components=n_components,
            features=features
        )
        
        return jsonify(pca_result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/features/categories', methods=['GET'])
@jwt_required()
def get_feature_categories():
    """Get feature categories with counts"""
    try:
        categories = feature_service.get_feature_categories()
        return jsonify(categories), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
