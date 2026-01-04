"""
Smart Grid Energy Monitoring Dashboard - Main Application Entry Point
"""
import os
from app import create_app
from app.config import Config

# Create Flask application instance
app = create_app(Config)

if __name__ == '__main__':
    # Get configuration from environment
    host = os.getenv('API_HOST', '0.0.0.0')
    port = int(os.getenv('API_PORT', 5000))
    debug = os.getenv('DEBUG', 'True').lower() == 'true'
    
    print(f"🚀 Starting Smart Grid Dashboard API...")
    print(f"📍 Server: http://{host}:{port}")
    print(f"📚 API Docs: http://{host}:{port}/api/docs")
    print(f"🔧 Debug Mode: {debug}")
    
    # Run the application
    app.run(
        host=host,
        port=port,
        debug=debug,
        threaded=True
    )
