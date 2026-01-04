import { useEffect } from 'react';
import { Grid, Typography, Box } from '@mui/material';
import {
  BoltRounded,
  TrendingUp,
  Speed,
  Warning,
} from '@mui/icons-material';
import MetricCard from '../../components/MetricCard/MetricCard';
import { useAppDispatch, useAppSelector } from '../../store/hooks';
import { dataService, metricsService, alertService } from '../../services/api';
import { setSummary, setQuality } from '../../store/slices/dataSlice';
import { setLSTMMetrics } from '../../store/slices/metricsSlice';
import { setAlerts, setSummary as setAlertSummary } from '../../store/slices/alertsSlice';

export default function Dashboard() {
  const dispatch = useAppDispatch();
  const { summary, quality } = useAppSelector((state) => state.data);
  const { alerts, summary: alertSummary } = useAppSelector((state) => state.alerts);

  useEffect(() => {
    loadDashboardData();
  }, []);

  const loadDashboardData = async () => {
    try {
      const [summaryData, qualityData, metricsData, alertsData, alertSummaryData] = await Promise.all([
        dataService.getSummary({ system: 'all' }),
        dataService.getQuality(),
        metricsService.getLSTM({}),
        alertService.getAlerts({ status: 'active', per_page: 5 }),
        alertService.getSummary(),
      ]);

      dispatch(setSummary(summaryData));
      dispatch(setQuality(qualityData));
      dispatch(setLSTMMetrics(metricsData.metrics || []));
      dispatch(setAlerts(alertsData.alerts || []));
      dispatch(setAlertSummary(alertSummaryData));
    } catch (error) {
      console.error('Error loading dashboard data:', error);
    }
  };

  return (
    <Box>
      <Typography variant="h4" gutterBottom fontWeight="bold">
        Dashboard Overview
      </Typography>
      <Typography variant="body2" color="text.secondary" mb={3}>
        Real-time energy monitoring and system performance
      </Typography>

      <Grid container spacing={3}>
        <Grid item xs={12} sm={6} md={3}>
          <MetricCard
            title="Total Energy"
            value={summary?.statistics?.['TOUR_A_kWh']?.sum?.toFixed(0) || '0'}
            unit="kWh"
            icon={<BoltRounded />}
            color="primary.main"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <MetricCard
            title="Average Power"
            value={summary?.statistics?.['TOUR_A_kW']?.mean?.toFixed(2) || '0'}
            unit="kW"
            icon={<TrendingUp />}
            color="secondary.main"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <MetricCard
            title="Data Quality"
            value={quality?.completeness?.toFixed(1) || '0'}
            unit="%"
            icon={<Speed />}
            color="success.main"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <MetricCard
            title="Active Alerts"
            value={alertSummary?.active_alerts || 0}
            icon={<Warning />}
            color="warning.main"
          />
        </Grid>
      </Grid>

      <Typography variant="h6" mt={4} mb={2}>
        Quick Overview
      </Typography>
      <Typography variant="body2" color="text.secondary">
        This is the main dashboard showing key metrics. Navigate using the sidebar to access:
      </Typography>
      <Box component="ul" mt={2}>
        <li>Time Series Analysis - View detailed electrical parameter trends</li>
        <li>Model Performance - Compare LSTM and GRU prediction accuracy</li>
        <li>Predictions - Generate forecasts for energy consumption</li>
        <li>Feature Analysis - Explore correlations and distributions</li>
        <li>System Health - Monitor alerts and system status</li>
        <li>Data Management - Upload and manage data files</li>
        <li>Reports - Generate and export custom reports</li>
      </Box>
    </Box>
  );
}
