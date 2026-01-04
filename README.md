# Smart Grid Energy Monitoring & Prediction System

A professional, interactive web-based dashboard for visualizing and analyzing smart grid energy data with LSTM and GRU model predictions for TOUR_A and TOUR_C electrical systems.

## Features

### Dashboard Pages
- **Home/Overview**: Key metrics cards, real-time stats, system health
- **Time Series Analysis**: Interactive charts with zoom/pan, multi-parameter comparison
- **Model Performance**: LSTM vs GRU metrics, feature-by-feature accuracy
- **Predictions**: Real-time forecasting (15 min to 7 days), confidence intervals
- **Feature Analysis**: Correlation matrix, distribution plots, PCA visualization
- **System Health & Alerts**: Monitoring dashboard, alert management
- **Data Management**: Upload, preprocessing, quality metrics
- **Reports & Export**: PDF/Excel generation, custom reports

### Key Capabilities
- 📊 Real-time data visualization with 5,887+ records
- 🤖 LSTM/GRU model predictions for 303 electrical measurements
- ⚡ 15-minute interval monitoring for TOUR_A and TOUR_C systems
- 📈 Interactive charts with Plotly.js (zoom, pan, export)
- 🔔 Anomaly detection and alert system
- 📱 Responsive design for mobile and desktop
- 🔒 JWT authentication with role-based access control

## Technology Stack

### Frontend
- React 18 with TypeScript
- Material-UI (MUI) for components
- Plotly.js for interactive charts
- Redux Toolkit for state management
- Axios for API calls
- React Router for navigation

### Backend
- Python 3.9+
- Flask/FastAPI for REST API
- TensorFlow/Keras for model loading
- Pandas for data processing
- SQLAlchemy for database ORM
- Redis for caching
- JWT for authentication

### Database
- PostgreSQL for time-series data
- Redis for real-time caching

### DevOps
- Docker & Docker Compose
- GitHub Actions for CI/CD
- Prometheus & Grafana for monitoring

## Project Structure

```
smart-grid-web/
├── frontend/                 # React TypeScript application
│   ├── public/
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   ├── pages/           # Dashboard pages
│   │   ├── services/        # API services
│   │   ├── store/           # Redux store
│   │   ├── types/           # TypeScript types
│   │   ├── utils/           # Utility functions
│   │   └── App.tsx
│   ├── package.json
│   └── tsconfig.json
│
├── backend/                  # Python API server
│   ├── app/
│   │   ├── api/             # API routes
│   │   ├── models/          # Database models
│   │   ├── services/        # Business logic
│   │   ├── ml/              # ML model loading
│   │   ├── utils/           # Utilities
│   │   └── config.py
│   ├── requirements.txt
│   └── run.py
│
├── database/                 # Database setup
│   ├── migrations/
│   └── init.sql
│
├── models/                   # ML models and data
│   ├── lstm_DS_SEP_OC.h5
│   ├── scaler_DS_SEP_OC.pkl
│   └── data/
│       └── September_October_COMBINED_Final.csv
│
├── docker/                   # Docker configuration
│   ├── Dockerfile.frontend
│   ├── Dockerfile.backend
│   └── docker-compose.yml
│
├── docs/                     # Documentation
│   ├── API.md
│   ├── USER_MANUAL.md
│   └── ARCHITECTURE.md
│
└── tests/                    # Test files
    ├── frontend/
    └── backend/
```

## Getting Started

### Prerequisites
- Node.js 16+ and npm
- Python 3.9+
- PostgreSQL 13+
- Redis 6+
- Docker & Docker Compose (optional)

### Installation

#### 1. Clone the Repository
```bash
cd "c:\Users\lenovo\Desktop\smart grid web"
```

#### 2. Backend Setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # On Windows
pip install -r requirements.txt

# Configure environment variables
copy .env.example .env
# Edit .env with your database credentials
```

#### 3. Frontend Setup
```bash
cd frontend
npm install
```

#### 4. Database Setup
```bash
# Create PostgreSQL database
psql -U postgres
CREATE DATABASE smartgrid;
\q

# Run migrations
cd backend
python manage.py db upgrade
```

#### 5. Add Model Files
Place your model files in the `models/` directory:
- `lstm_DS_SEP_OC.h5`
- `scaler_DS_SEP_OC.pkl`
- `data/September_October_COMBINED_Final.csv`
- `lstm_metrics_per_feature.csv`
- `lstm_model_summary.csv`
- `gru_metrics_per_feature.csv`
- `gru_model_summary.csv`

### Running the Application

#### Development Mode

**Backend:**
```bash
cd backend
venv\Scripts\activate
python run.py
# Server runs on http://localhost:5000
```

**Frontend:**
```bash
cd frontend
npm start
# Application opens at http://localhost:3000
```

#### Using Docker
```bash
docker-compose up
# Frontend: http://localhost:3000
# Backend: http://localhost:5000
# PostgreSQL: localhost:5432
# Redis: localhost:6379
```

## API Documentation

Once the backend is running, access the interactive API documentation at:
- Swagger UI: http://localhost:5000/api/docs
- ReDoc: http://localhost:5000/api/redoc

### Key Endpoints
- `GET /api/data/timeseries` - Retrieve time-series data
- `POST /api/predictions` - Generate predictions
- `GET /api/metrics/lstm` - Get LSTM performance metrics
- `GET /api/metrics/gru` - Get GRU performance metrics
- `GET /api/features` - List all features
- `GET /api/alerts` - Get system alerts

## Configuration

### Environment Variables

**Backend (.env):**
```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/smartgrid
REDIS_URL=redis://localhost:6379/0

# Security
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-here

# Models
MODEL_PATH=../models/lstm_DS_SEP_OC.h5
SCALER_PATH=../models/scaler_DS_SEP_OC.pkl
DATA_PATH=../models/data/

# API
API_HOST=0.0.0.0
API_PORT=5000
```

**Frontend (.env):**
```env
REACT_APP_API_URL=http://localhost:5000/api
REACT_APP_WS_URL=ws://localhost:5000/ws
```

## Testing

### Backend Tests
```bash
cd backend
pytest tests/ -v --cov=app
```

### Frontend Tests
```bash
cd frontend
npm test
npm run test:coverage
```

## Deployment

### Production Build

**Frontend:**
```bash
cd frontend
npm run build
# Creates optimized build in build/
```

**Backend:**
```bash
cd backend
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

### Docker Deployment
```bash
docker-compose -f docker-compose.prod.yml up -d
```

## Data Structure

### Dataset Details
- **Time Period**: September 1, 2024 - November 1, 2024
- **Frequency**: 15-minute intervals
- **Records**: 5,887
- **Features**: 303 electrical measurements
- **Systems**: TOUR_A (including CLIM_TOUR_A) and TOUR_C
- **Measurement Types**: kWh, kW, kvar, Hz, PF, Current (A), Voltage (V)

## Performance Requirements
- Page load time: < 3 seconds
- Chart rendering: < 1 second for 5000 data points
- API response time: < 500ms
- Support for 50+ concurrent users
- Mobile responsive design

## Security Features
- JWT token-based authentication
- Role-based access control (Admin, Analyst, Viewer)
- HTTPS encryption
- API rate limiting
- Session timeout (30 minutes)
- Audit logging

## Monitoring & Logging
- Prometheus metrics at `/metrics`
- Grafana dashboards
- ELK Stack for centralized logging
- Health check endpoint: `/health`

## Contributing
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License
This project is proprietary and confidential.

## Support
For support, email your-support-email@example.com or create an issue in the repository.

## Authors
- Your Name - Initial work

## Acknowledgments
- TensorFlow/Keras for model framework
- Material-UI for component library
- Plotly.js for visualization
