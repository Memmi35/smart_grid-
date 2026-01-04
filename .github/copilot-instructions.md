# Smart Grid Energy Monitoring Dashboard - Development Guidelines

## Project Overview
Full-stack Smart Grid Energy Monitoring & Prediction System with LSTM/GRU models for TOUR_A and TOUR_C electrical systems.

## Tech Stack
- **Frontend**: React + TypeScript, Material-UI, Plotly.js, Redux
- **Backend**: Python Flask/FastAPI, TensorFlow/Keras, Pandas
- **Database**: PostgreSQL (time-series), Redis (caching)
- **Deployment**: Docker, GitHub Actions

## Code Style Guidelines
- TypeScript: Use strict mode, prefer interfaces over types
- Python: Follow PEP 8, type hints required
- Components: Functional components with hooks
- API: RESTful design, JWT authentication
- Testing: 80% minimum coverage

## Color Scheme
- Primary: #2196F3 (Electric Blue)
- Secondary: #4CAF50 (Energy Green)
- Warning: #FFC107 (Amber)
- Error: #F44336 (Red)

## Project Structure
- `/frontend` - React TypeScript application
- `/backend` - Python API server
- `/database` - Migration scripts and schemas
- `/models` - ML model utilities
- `/docker` - Container configurations

## Development Commands
- Frontend: `npm start` (port 3000)
- Backend: `python run.py` (port 5000)
- Database: `docker-compose up db`
