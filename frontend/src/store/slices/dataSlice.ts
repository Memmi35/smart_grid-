import { createSlice, PayloadAction } from '@reduxjs/toolkit';

interface TimeSeriesData {
  timestamp: string;
  [key: string]: any;
}

interface DataState {
  timeSeriesData: TimeSeriesData[];
  summary: any;
  quality: any;
  loading: boolean;
  error: string | null;
  selectedSystem: 'all' | 'TOUR_A' | 'TOUR_C';
  dateRange: {
    start: string | null;
    end: string | null;
  };
}

const initialState: DataState = {
  timeSeriesData: [],
  summary: null,
  quality: null,
  loading: false,
  error: null,
  selectedSystem: 'all',
  dateRange: {
    start: null,
    end: null,
  },
};

const dataSlice = createSlice({
  name: 'data',
  initialState,
  reducers: {
    fetchDataStart: (state) => {
      state.loading = true;
      state.error = null;
    },
    fetchDataSuccess: (state, action: PayloadAction<TimeSeriesData[]>) => {
      state.timeSeriesData = action.payload;
      state.loading = false;
    },
    fetchDataFailure: (state, action: PayloadAction<string>) => {
      state.loading = false;
      state.error = action.payload;
    },
    setSelectedSystem: (state, action: PayloadAction<'all' | 'TOUR_A' | 'TOUR_C'>) => {
      state.selectedSystem = action.payload;
    },
    setDateRange: (state, action: PayloadAction<{ start: string | null; end: string | null }>) => {
      state.dateRange = action.payload;
    },
    setSummary: (state, action: PayloadAction<any>) => {
      state.summary = action.payload;
    },
    setQuality: (state, action: PayloadAction<any>) => {
      state.quality = action.payload;
    },
  },
});

export const {
  fetchDataStart,
  fetchDataSuccess,
  fetchDataFailure,
  setSelectedSystem,
  setDateRange,
  setSummary,
  setQuality,
} = dataSlice.actions;

export default dataSlice.reducer;
