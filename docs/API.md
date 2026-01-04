# API Documentation

## Base URL
```
http://localhost:5000/api
```

## Authentication

All endpoints (except login/register) require JWT authentication.

**Headers:**
```
Authorization: Bearer <access_token>
```

## Endpoints

### Authentication

#### Login
```http
POST /api/auth/login
```

**Request:**
```json
{
  "email": "admin@smartgrid.com",
  "password": "admin123"
}
```

**Response:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": {
    "id": 1,
    "email": "admin@smartgrid.com",
    "username": "admin",
    "role": "admin"
  }
}
```

### Data Endpoints

#### Get Time Series Data
```http
GET /api/data/timeseries?system=TOUR_A&start_date=2024-09-01&end_date=2024-11-01
```

**Query Parameters:**
- `system` (optional): `all`, `TOUR_A`, `TOUR_C`
- `start_date` (optional): ISO date string
- `end_date` (optional): ISO date string
- `features` (optional): Array of feature names
- `interval` (optional): `15min`, `1hour`, `1day`
- `page` (optional): Page number (default: 1)
- `per_page` (optional): Items per page (default: 100)

#### Get Data Summary
```http
GET /api/data/summary?system=all
```

#### Get Data Quality
```http
GET /api/data/quality
```

### Prediction Endpoints

#### Generate Prediction
```http
POST /api/predictions/predict
```

**Request:**
```json
{
  "model_type": "lstm",
  "features": ["TOUR_A_kWh", "TOUR_A_kW"],
  "horizon": "1hour",
  "system": "TOUR_A",
  "timestamp": "2024-11-01T12:00:00"
}
```

### Metrics Endpoints

#### Get LSTM Metrics
```http
GET /api/metrics/lstm
```

#### Get GRU Metrics
```http
GET /api/metrics/gru
```

#### Compare Models
```http
GET /api/metrics/comparison
```

### Feature Endpoints

#### List Features
```http
GET /api/features?system=TOUR_A
```

#### Get Feature Details
```http
GET /api/features/TOUR_A_kWh
```

#### Get Correlations
```http
GET /api/features/correlations?features=TOUR_A_kWh,TOUR_A_kW
```

### Alert Endpoints

#### Get Alerts
```http
GET /api/alerts?status=active&severity=critical
```

#### Create Alert
```http
POST /api/alerts
```

**Request:**
```json
{
  "name": "High Power Alert",
  "condition": "greater_than",
  "threshold": 500,
  "severity": "warning",
  "feature": "TOUR_A_kW",
  "system": "TOUR_A"
}
```

### Report Endpoints

#### Generate Report
```http
POST /api/reports/generate
```

#### Export Data
```http
GET /api/reports/export?format=csv&type=timeseries
```

## Error Responses

All errors follow this format:
```json
{
  "error": "Error message description"
}
```

**Status Codes:**
- `200` - Success
- `201` - Created
- `400` - Bad Request
- `401` - Unauthorized
- `404` - Not Found
- `500` - Internal Server Error
