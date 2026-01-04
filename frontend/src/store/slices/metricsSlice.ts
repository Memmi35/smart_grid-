import { createSlice, PayloadAction } from '@reduxjs/toolkit';

interface Metric {
  feature: string;
  rmse: number;
  mae: number;
  r2: number;
  mse?: number;
}

interface MetricsState {
  lstmMetrics: Metric[];
  gruMetrics: Metric[];
  comparison: any;
  loading: boolean;
  error: string | null;
}

const initialState: MetricsState = {
  lstmMetrics: [],
  gruMetrics: [],
  comparison: null,
  loading: false,
  error: null,
};

const metricsSlice = createSlice({
  name: 'metrics',
  initialState,
  reducers: {
    fetchMetricsStart: (state) => {
      state.loading = true;
      state.error = null;
    },
    setLSTMMetrics: (state, action: PayloadAction<Metric[]>) => {
      state.lstmMetrics = action.payload;
      state.loading = false;
    },
    setGRUMetrics: (state, action: PayloadAction<Metric[]>) => {
      state.gruMetrics = action.payload;
      state.loading = false;
    },
    setComparison: (state, action: PayloadAction<any>) => {
      state.comparison = action.payload;
    },
    fetchMetricsFailure: (state, action: PayloadAction<string>) => {
      state.loading = false;
      state.error = action.payload;
    },
  },
});

export const {
  fetchMetricsStart,
  setLSTMMetrics,
  setGRUMetrics,
  setComparison,
  fetchMetricsFailure,
} = metricsSlice.actions;

export default metricsSlice.reducer;
