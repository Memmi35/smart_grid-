export interface User {
  id: number;
  email: string;
  username: string;
  role: 'admin' | 'analyst' | 'viewer';
  created_at?: string;
  last_login?: string;
}

export interface TimeSeriesData {
  timestamp: string;
  [key: string]: any;
}

export interface Metric {
  feature: string;
  rmse: number;
  mae: number;
  r2: number;
  mse?: number;
}

export interface Alert {
  id: number;
  name: string;
  description?: string;
  condition: string;
  threshold?: number;
  feature?: string;
  system: 'all' | 'TOUR_A' | 'TOUR_C';
  severity: 'info' | 'warning' | 'critical';
  status: 'active' | 'acknowledged' | 'resolved';
  enabled: boolean;
  triggered_at?: string;
  acknowledged_at?: string;
  created_at: string;
}

export interface Prediction {
  timestamp: string;
  value: number;
  confidence_lower: number;
  confidence_upper: number;
}

export interface FeaturePrediction {
  feature: string;
  predictions: Prediction[];
}

export interface ChartData {
  x: any[];
  y: any[];
  type?: string;
  name?: string;
  mode?: string;
  line?: any;
  marker?: any;
}
