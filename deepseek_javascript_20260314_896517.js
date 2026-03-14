import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_URL,
  headers: { 'Content-Type': 'application/json' }
});

// Add token to requests if available
api.interceptors.request.use(config => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const login = (email, password) => 
  api.post('/auth/login', { email, password });

export const calculateCWR = (data) => 
  api.post('/calculate/cwr', data).then(res => res.data);

export const getEquipment = (params) => 
  api.get('/equipment', { params }).then(res => res.data);

export const saveProject = (project) => 
  api.post('/projects', project).then(res => res.data);