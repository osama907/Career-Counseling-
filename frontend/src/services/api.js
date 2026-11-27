import axios from 'axios';

const API_BASE = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
  },
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const authService = {
  register: (data) => api.post('/api/auth/register', data),
  login: (data) => api.post('/api/auth/login', data),
  getProfile: () => api.get('/api/auth/profile'),
};

export const studentService = {
  saveProfile: (profile) => api.post('/api/students/profile', profile),
  getProfile: () => api.get('/api/students/profile'),
  submitAssessment: (data) => api.post('/api/assessment/submit', data),
  getResults: () => api.get('/api/assessment/results'),
};

export const predictionService = {
  getRecommendations: () => api.post('/api/predictions/recommend'),
  getHistory: () => api.get('/api/predictions/history'),
  getExplanation: (id) => api.get(`/api/predictions/${id}/explanation`),
};

export const careerService = {
  getAllCareers: () => api.get('/api/careers'),
  getCareerDetail: (id) => api.get(`/api/careers/${id}`),
};

export const domainService = {
  getDomains: () => api.get('/api/domains'),
  getDomainDetail: (id) => api.get(`/api/domains/${id}`),
};

export const roadmapService = {
  getDomains: () => api.get('/api/roadmaps/domains'),
  getDomainRoadmap: (domainId, params = {}) => api.get(`/api/roadmaps/${domainId}`, { params }),
  getPersonalizedRoadmap: (data) => api.post('/api/roadmaps/personalized', data),
};

export const chatService = {
  sendMessage: (message, sessionId = 'default') =>
    api.post('/api/chat/message', { message, session_id: sessionId, include_profile: true }),
  getHistory: () => api.get('/api/chat/history'),
};

export default api;

