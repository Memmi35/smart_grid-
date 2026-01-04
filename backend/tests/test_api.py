"""
Test API endpoints
"""
def test_health_endpoint(client):
    """Test health check endpoint"""
    response = client.get('/health')
    assert response.status_code == 200
    data = response.get_json()
    assert 'status' in data
    assert data['status'] == 'healthy'

def test_api_root(client):
    """Test API root endpoint"""
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert 'message' in data

def test_api_docs(client):
    """Test API documentation endpoint"""
    response = client.get('/api/docs')
    assert response.status_code == 200
