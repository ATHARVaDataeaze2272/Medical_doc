import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const authAPI = {
  login: (email, password) =>
    api.post('/auth/login', { email, password }),

  register: (userData) =>
    api.post('/auth/register', userData),

  getPatients: () =>
    api.get('/auth/patients'),
};

export const documentAPI = {
  upload: (formData) =>
    api.post('/documents/upload', formData),

  list: () =>
    api.get('/documents/list'),

  download: (documentId) =>
    api.get(`/documents/download/${documentId}`, {
      responseType: 'blob',
    }),
};

export default api;
