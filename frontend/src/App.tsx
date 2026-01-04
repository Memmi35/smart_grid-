import { Routes, Route, Navigate } from 'react-router-dom';
import Layout from './components/Layout/Layout';
import Dashboard from './pages/Dashboard/Dashboard';
import TimeSeriesPage from './pages/TimeSeries/TimeSeriesPage';
import ModelPerformance from './pages/ModelPerformance/ModelPerformance';
import Predictions from './pages/Predictions/Predictions';
import FeatureAnalysis from './pages/FeatureAnalysis/FeatureAnalysis';
import SystemHealth from './pages/SystemHealth/SystemHealth';
import DataManagement from './pages/DataManagement/DataManagement';
import Reports from './pages/Reports/Reports';
import Login from './pages/Auth/Login';
import { useAppSelector } from './store/hooks';

function App() {
  const { isAuthenticated } = useAppSelector((state) => state.auth);

  if (!isAuthenticated) {
    return <Login />;
  }

  return (
    <Layout>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/timeseries" element={<TimeSeriesPage />} />
        <Route path="/models" element={<ModelPerformance />} />
        <Route path="/predictions" element={<Predictions />} />
        <Route path="/features" element={<FeatureAnalysis />} />
        <Route path="/health" element={<SystemHealth />} />
        <Route path="/data" element={<DataManagement />} />
        <Route path="/reports" element={<Reports />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </Layout>
  );
}

export default App;
