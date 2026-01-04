-- Smart Grid Database Initialization Script

-- Create database (run this separately if needed)
-- CREATE DATABASE smartgrid;

-- Connect to smartgrid database
\c smartgrid;

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(120) UNIQUE NOT NULL,
    username VARCHAR(80) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) DEFAULT 'viewer',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP
);

-- Time series data table
CREATE TABLE IF NOT EXISTS timeseries_data (
    id SERIAL PRIMARY KEY,
    timestamp TIMESTAMP NOT NULL,
    system VARCHAR(50) NOT NULL,
    feature_name VARCHAR(200) NOT NULL,
    value DOUBLE PRECISION NOT NULL,
    unit VARCHAR(20),
    quality_flag BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for performance
CREATE INDEX IF NOT EXISTS idx_timeseries_timestamp ON timeseries_data(timestamp);
CREATE INDEX IF NOT EXISTS idx_timeseries_system ON timeseries_data(system);
CREATE INDEX IF NOT EXISTS idx_timeseries_feature ON timeseries_data(feature_name);
CREATE INDEX IF NOT EXISTS idx_timeseries_timestamp_system ON timeseries_data(timestamp, system);
CREATE INDEX IF NOT EXISTS idx_timeseries_timestamp_feature ON timeseries_data(timestamp, feature_name);

-- Alerts table
CREATE TABLE IF NOT EXISTS alerts (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    condition VARCHAR(100) NOT NULL,
    threshold DOUBLE PRECISION,
    feature VARCHAR(200),
    system VARCHAR(50) DEFAULT 'all',
    severity VARCHAR(20) NOT NULL,
    status VARCHAR(20) DEFAULT 'active',
    enabled BOOLEAN DEFAULT TRUE,
    triggered_at TIMESTAMP,
    acknowledged_at TIMESTAMP,
    acknowledged_by INTEGER REFERENCES users(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by INTEGER REFERENCES users(id)
);

-- Alert history table
CREATE TABLE IF NOT EXISTS alert_history (
    id SERIAL PRIMARY KEY,
    alert_id INTEGER REFERENCES alerts(id) ON DELETE CASCADE,
    triggered_value DOUBLE PRECISION,
    message TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_alert_history_timestamp ON alert_history(timestamp);

-- Prediction history table
CREATE TABLE IF NOT EXISTS prediction_history (
    id SERIAL PRIMARY KEY,
    timestamp TIMESTAMP NOT NULL,
    prediction_timestamp TIMESTAMP NOT NULL,
    model_type VARCHAR(20) NOT NULL,
    system VARCHAR(50) NOT NULL,
    feature_name VARCHAR(200) NOT NULL,
    predicted_value DOUBLE PRECISION NOT NULL,
    actual_value DOUBLE PRECISION,
    confidence_lower DOUBLE PRECISION,
    confidence_upper DOUBLE PRECISION,
    horizon VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by INTEGER REFERENCES users(id)
);

CREATE INDEX IF NOT EXISTS idx_prediction_timestamp ON prediction_history(timestamp);
CREATE INDEX IF NOT EXISTS idx_prediction_feature ON prediction_history(feature_name);

-- Insert default admin user (password: admin123)
-- Password hash generated with bcrypt
INSERT INTO users (email, username, password_hash, role) 
VALUES (
    'admin@smartgrid.com', 
    'admin', 
    'pbkdf2:sha256:260000$randomsalt$hashedpassword', 
    'admin'
) ON CONFLICT (email) DO NOTHING;

-- Create view for latest data
CREATE OR REPLACE VIEW latest_timeseries AS
SELECT DISTINCT ON (feature_name, system)
    feature_name,
    system,
    value,
    unit,
    timestamp
FROM timeseries_data
ORDER BY feature_name, system, timestamp DESC;

-- Grant permissions
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO smartgrid_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO smartgrid_user;
