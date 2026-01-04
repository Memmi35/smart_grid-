# Smart Grid Dashboard - Setup Checklist

## ✅ Pre-Installation Checklist

- [ ] Python 3.9+ installed
- [ ] Node.js 18+ installed
- [ ] PostgreSQL 13+ installed and running
- [ ] Redis 6+ installed (optional but recommended)
- [ ] Git installed
- [ ] Code editor (VS Code recommended)

## ✅ Project Setup Checklist

### 1. Initial Setup
- [ ] Navigate to project directory
- [ ] Review README.md
- [ ] Review QUICKSTART.md

### 2. Backend Setup
- [ ] Navigate to `backend/` directory
- [ ] Create Python virtual environment: `python -m venv venv`
- [ ] Activate virtual environment: `.\venv\Scripts\Activate.ps1`
- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Copy `.env.example` to `.env`
- [ ] Update `.env` with your database credentials

### 3. Frontend Setup
- [ ] Navigate to `frontend/` directory
- [ ] Install dependencies: `npm install`
- [ ] Copy `.env.example` to `.env`
- [ ] Review `.env` configuration

### 4. Database Setup
- [ ] Start PostgreSQL service
- [ ] Create database: `CREATE DATABASE smartgrid;`
- [ ] Run initialization script: `psql -U postgres -d smartgrid -f database\init.sql`
- [ ] Verify tables created successfully

### 5. Model Files Setup
- [ ] Create `models/` directory if not exists
- [ ] Create `models/data/` subdirectory
- [ ] Copy `lstm_DS_SEP_OC.h5` to `models/`
- [ ] Copy `scaler_DS_SEP_OC.pkl` to `models/`
- [ ] Copy `September_October_COMBINED_Final.csv` to `models/data/`
- [ ] Copy `lstm_metrics_per_feature.csv` to `models/data/`
- [ ] Copy `lstm_model_summary.csv` to `models/data/`
- [ ] Copy `gru_metrics_per_feature.csv` to `models/data/` (if available)
- [ ] Copy `gru_model_summary.csv` to `models/data/` (if available)

### 6. Testing Setup
- [ ] Backend: Run `pytest tests/ -v`
- [ ] Frontend: Run `npm run lint`
- [ ] Frontend: Run `npm run type-check`

## ✅ Running the Application

### Development Mode
- [ ] Terminal 1: Start backend (`cd backend && .\venv\Scripts\Activate.ps1 && python run.py`)
- [ ] Terminal 2: Start frontend (`cd frontend && npm run dev`)
- [ ] Open browser to http://localhost:3000
- [ ] Login with admin@smartgrid.com / admin123

### Docker Mode
- [ ] Install Docker Desktop
- [ ] Run `docker-compose up`
- [ ] Wait for all services to start
- [ ] Open browser to http://localhost:3000

## ✅ Verification Checklist

### Backend
- [ ] Backend running on http://localhost:5000
- [ ] API docs accessible at http://localhost:5000/api/docs
- [ ] Health check returns 200: http://localhost:5000/health
- [ ] Database connection successful
- [ ] Redis connection successful (if using)
- [ ] Model files loaded without errors

### Frontend
- [ ] Frontend running on http://localhost:3000
- [ ] Login page loads correctly
- [ ] Can login successfully
- [ ] Dashboard displays metrics
- [ ] All navigation links work
- [ ] No console errors

### Features
- [ ] Authentication works (login/logout)
- [ ] Dashboard shows key metrics
- [ ] Time Series page accessible
- [ ] Model Performance page accessible
- [ ] Predictions page accessible
- [ ] Feature Analysis page accessible
- [ ] System Health page accessible
- [ ] Data Management page accessible
- [ ] Reports page accessible

## ✅ Post-Setup Tasks

### Configuration
- [ ] Update SECRET_KEY in backend/.env
- [ ] Update JWT_SECRET_KEY in backend/.env
- [ ] Configure SMTP settings for email alerts (if needed)
- [ ] Review and update CORS_ORIGINS if needed

### Security
- [ ] Change default admin password
- [ ] Review user roles and permissions
- [ ] Set up HTTPS for production
- [ ] Configure firewall rules

### Data
- [ ] Verify data loaded correctly
- [ ] Check data quality metrics
- [ ] Test time series queries
- [ ] Test predictions functionality

### Monitoring
- [ ] Set up alert rules
- [ ] Configure notification channels
- [ ] Test alert triggering
- [ ] Review system health dashboard

## ✅ Production Deployment Checklist

### Pre-Deployment
- [ ] Run all tests
- [ ] Update environment variables for production
- [ ] Set DEBUG=False in backend/.env
- [ ] Build frontend for production: `npm run build`
- [ ] Set up production database
- [ ] Configure backup strategy

### Deployment
- [ ] Deploy to production server
- [ ] Set up SSL certificates
- [ ] Configure reverse proxy (nginx/Apache)
- [ ] Set up monitoring (Prometheus/Grafana)
- [ ] Configure logging (ELK Stack)
- [ ] Set up automated backups

### Post-Deployment
- [ ] Verify all services running
- [ ] Test all functionality
- [ ] Monitor performance metrics
- [ ] Check error logs
- [ ] Test fail-over scenarios

## 📝 Common Issues and Solutions

### Backend won't start
- Check PostgreSQL is running
- Verify database credentials in .env
- Ensure all dependencies installed
- Check Python version (3.9+)

### Frontend won't start
- Delete node_modules and reinstall: `npm install`
- Clear npm cache: `npm cache clean --force`
- Check Node.js version (18+)

### Database connection error
- Verify PostgreSQL service is running
- Check DATABASE_URL in .env
- Ensure database 'smartgrid' exists
- Verify user permissions

### Model loading error
- Verify .h5 and .pkl files are in models/ directory
- Check file paths in backend/.env
- Ensure TensorFlow installed correctly

### CORS errors
- Check CORS_ORIGINS in backend/.env
- Verify frontend URL matches
- Clear browser cache

## 🎯 Success Criteria

Your setup is complete when:
- ✅ Backend API responds to requests
- ✅ Frontend loads without errors
- ✅ Can login successfully
- ✅ Dashboard displays data
- ✅ All pages are accessible
- ✅ API documentation is accessible
- ✅ No console errors

## 📞 Need Help?

- Review README.md for detailed information
- Check QUICKSTART.md for setup instructions
- Review docs/API.md for API details
- Check PROJECT_SUMMARY.md for overview

---

**Quick Start Command:**
```powershell
.\setup.ps1
```

This automated script will handle most of the setup for you!
