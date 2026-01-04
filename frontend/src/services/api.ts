import axios, { AxiosInstance, AxiosRequestConfig, AxiosResponse } from 'axios';

const API_URL = import.meta.env.REACT_APP_API_URL || 'http://localhost:5000/api';

class ApiClient {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: API_URL,
      headers: {
        'Content-Type': 'application/json',
      },
      timeout: 30000,
    });

    // Request interceptor
    this.client.interceptors.request.use(
      (config) => {
        const token = localStorage.getItem('token');
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => Promise.reject(error)
    );

    // Response interceptor
    this.client.interceptors.response.use(
      (response) => response,
      (error) => {
        if (error.response?.status === 401) {
          localStorage.removeItem('token');
          localStorage.removeItem('user');
          window.location.href = '/login';
        }
        return Promise.reject(error);
      }
    );
  }

  async get<T = any>(url: string, config?: AxiosRequestConfig): Promise<T> {
    const response: AxiosResponse<T> = await this.client.get(url, config);
    return response.data;
  }

  async post<T = any>(url: string, data?: any, config?: AxiosRequestConfig): Promise<T> {
    const response: AxiosResponse<T> = await this.client.post(url, data, config);
    return response.data;
  }

  async put<T = any>(url: string, data?: any, config?: AxiosRequestConfig): Promise<T> {
    const response: AxiosResponse<T> = await this.client.put(url, data, config);
    return response.data;
  }

  async delete<T = any>(url: string, config?: AxiosRequestConfig): Promise<T> {
    const response: AxiosResponse<T> = await this.client.delete(url, config);
    return response.data;
  }
}

export const apiClient = new ApiClient();

// API Service Functions
export const authService = {
  login: (email: string, password: string) =>
    apiClient.post('/auth/login', { email, password }),
  register: (data: any) => apiClient.post('/auth/register', data),
  getCurrentUser: () => apiClient.get('/auth/me'),
};

export const dataService = {
  getTimeSeries: (params: any) => apiClient.get('/data/timeseries', { params }),
  getSummary: (params: any) => apiClient.get('/data/summary', { params }),
  getQuality: () => apiClient.get('/data/quality'),
  getLatest: (params: any) => apiClient.get('/data/latest', { params }),
  uploadData: (file: File) => {
    const formData = new FormData();
    formData.append('file', file);
    return apiClient.post('/data/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
  },
};

export const predictionService = {
  predict: (data: any) => apiClient.post('/predictions/predict', data),
  batchPredict: (data: any) => apiClient.post('/predictions/batch', data),
  getHistory: (params: any) => apiClient.get('/predictions/history', { params }),
  getAccuracy: (params: any) => apiClient.get('/predictions/accuracy', { params }),
};

export const metricsService = {
  getLSTM: (params: any) => apiClient.get('/metrics/lstm', { params }),
  getGRU: (params: any) => apiClient.get('/metrics/gru', { params }),
  getComparison: (params: any) => apiClient.get('/metrics/comparison', { params }),
  getSummary: () => apiClient.get('/metrics/summary'),
  getBestWorst: (params: any) => apiClient.get('/metrics/best-worst', { params }),
};

export const featureService = {
  getFeatures: (params: any) => apiClient.get('/features', { params }),
  getFeatureDetails: (featureName: string) => apiClient.get(`/features/${featureName}`),
  getCorrelations: (params: any) => apiClient.get('/features/correlations', { params }),
  getDistribution: (params: any) => apiClient.get('/features/distribution', { params }),
  getPCA: (params: any) => apiClient.get('/features/pca', { params }),
  getCategories: () => apiClient.get('/features/categories'),
};

export const alertService = {
  getAlerts: (params: any) => apiClient.get('/alerts', { params }),
  createAlert: (data: any) => apiClient.post('/alerts', data),
  updateAlert: (id: number, data: any) => apiClient.put(`/alerts/${id}`, data),
  deleteAlert: (id: number) => apiClient.delete(`/alerts/${id}`),
  acknowledgeAlert: (id: number) => apiClient.post(`/alerts/${id}/acknowledge`),
  checkAlerts: () => apiClient.post('/alerts/check'),
  getSummary: () => apiClient.get('/alerts/summary'),
};

export const reportService = {
  generateReport: (data: any) => apiClient.post('/reports/generate', data),
  exportData: (params: any) => apiClient.get('/reports/export', { params, responseType: 'blob' }),
  generatePDF: (data: any) => apiClient.post('/reports/pdf', data, { responseType: 'blob' }),
  scheduleReport: (data: any) => apiClient.post('/reports/schedule', data),
  getTemplates: () => apiClient.get('/reports/templates'),
};
