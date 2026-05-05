import axios from 'axios';

const apiClient = axios.create({
  baseURL: 'http://localhost:8000',
  timeout: 10000,
});

export const getPackageTours = () => apiClient.get('/package-tours');
export const getPackageTour = (id) => apiClient.get(`/package-tours/${id}`);
export const createPackageTour = (data) => apiClient.post('/package-tours/', data);
