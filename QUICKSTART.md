# Smart Grid Energy Monitoring Dashboard - Quick Start Guide

## Prerequisites

Ensure you have the following installed:
- Python 3.9+
- Node.js 18+
- PostgreSQL 13+
- Redis 6+
- Docker & Docker Compose (optional)

## Installation Steps

### 1. Clone and Navigate
```bash
cd "c:\Users\lenovo\Desktop\smart grid web"
```

### 2. Set Up Environment Variables

**Backend:**
```bash
cd backend
copy .env.example .env
# Edit .env with your database credentials
```

**Frontend:**
```bash
cd frontend
copy .env.example .env
# Edit .env if needed
```

### 3. Install Dependencies

**Backend:**
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**Frontend:**
```bash
cd frontend
npm install
```

### 4. Set Up Database
```bash
# Create database
psql -U postgres
CREATE DATABASE smartgrid;
\q

# Run initialization script
psql -U postgres -d smartgrid -f database\init.sql
```

### 5. Add Your Model Files

Place these files in the `models/` directory:
- `lstm_DS_SEP_OC.h5` - LSTM model file
- `scaler_DS_SEP_OC.pkl` - Data scaler
- `data/September_October_COMBINED_Final.csv` - Main dataset
- `data/lstm_metrics_per_feature.csv` - LSTM metrics
- `data/lstm_model_summary.csv` - LSTM summary
- `data/gru_metrics_per_feature.csv` - GRU metrics (optional)
- `data/gru_model_summary.csv` - GRU summary (optional)

## Running the Application

### Option 1: Development Mode

**Terminal 1 - Backend:**
```bash
cd backend
venv\Scripts\activate
python run.py
```
Backend runs on: http://localhost:5000

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```
Frontend runs on: http://localhost:3000

### Option 2: Docker Compose
```bash
docker-compose up
```

## Default Credentials

- **Email:** admin@smartgrid.com
- **Password:** admin123

## API Documentation

Once the backend is running, access:
- API Docs: http://localhost:5000/api/docs
- Health Check: http://localhost:5000/health

## Project Structure

```
smart-grid-web/
├── backend/          # Python Flask API
├── frontend/         # React TypeScript app
├── database/         # SQL scripts
├── models/           # ML models and data
├── docker/           # Docker configuration
└── docs/             # Documentation
```

## Troubleshooting

### Backend Issues
- Ensure PostgreSQL is running
- Check database credentials in `.env`
- Verify Python dependencies are installed

### Frontend Issues
- Clear npm cache: `npm cache clean --force`
- Delete `node_modules` and reinstall: `npm install`
- Check API URL in `.env`

### Database Issues
- Ensure PostgreSQL service is running
- Check connection string in `.env`
- Verify database exists: `psql -U postgres -l`

## Next Steps

1. Upload your data files to `models/data/`
2. Log in to the dashboard
3. Navigate through different pages using the sidebar
4. Generate predictions and analyze data
5. Set up alerts and monitoring rules

## Support

For issues or questions:
- Check the main README.md
- Review API documentation
- Contact: your-support-email@example.com
