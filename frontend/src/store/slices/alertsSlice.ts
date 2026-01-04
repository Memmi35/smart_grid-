import { createSlice, PayloadAction } from '@reduxjs/toolkit';

interface Alert {
  id: number;
  name: string;
  severity: 'info' | 'warning' | 'critical';
  status: 'active' | 'acknowledged' | 'resolved';
  triggered_at: string;
  message?: string;
}

interface AlertsState {
  alerts: Alert[];
  summary: any;
  loading: boolean;
  error: string | null;
}

const initialState: AlertsState = {
  alerts: [],
  summary: null,
  loading: false,
  error: null,
};

const alertsSlice = createSlice({
  name: 'alerts',
  initialState,
  reducers: {
    fetchAlertsStart: (state) => {
      state.loading = true;
      state.error = null;
    },
    setAlerts: (state, action: PayloadAction<Alert[]>) => {
      state.alerts = action.payload;
      state.loading = false;
    },
    setSummary: (state, action: PayloadAction<any>) => {
      state.summary = action.payload;
    },
    fetchAlertsFailure: (state, action: PayloadAction<string>) => {
      state.loading = false;
      state.error = action.payload;
    },
    acknowledgeAlert: (state, action: PayloadAction<number>) => {
      const alert = state.alerts.find((a) => a.id === action.payload);
      if (alert) {
        alert.status = 'acknowledged';
      }
    },
  },
});

export const {
  fetchAlertsStart,
  setAlerts,
  setSummary,
  fetchAlertsFailure,
  acknowledgeAlert,
} = alertsSlice.actions;

export default alertsSlice.reducer;
