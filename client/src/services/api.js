import axios from 'axios';

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || '/api',
  headers: {
    'Content-Type': 'application/json',
  },
});

const chatRetryDelays = [3000, 6000, 12000];
const transientStatuses = new Set([503]);

const sendChatMessage = async (data) => {
  let attempt = 0;

  while (true) {
    try {
      return await api.post('/chat', data);
    } catch (error) {
      const delay = chatRetryDelays[attempt];
      if (!delay || !transientStatuses.has(error.response?.status)) {
        throw error;
      }

      attempt += 1;
      await new Promise((resolve) => setTimeout(resolve, delay));
    }
  }
};

// Interceptor to attach JWT token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Interceptor to handle unauthenticated 401s
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response && error.response.status === 401) {
      // If token expired, clear and redirect if not on login/register page
      if (
        !window.location.pathname.includes('/login') &&
        !window.location.pathname.includes('/register') &&
        window.location.pathname !== '/'
      ) {
        localStorage.removeItem('token');
        localStorage.removeItem('user');
        window.location.href = '/login';
      }
    }
    return Promise.reject(error);
  }
);

export const authApi = {
  login: (data) => api.post('/auth/login', data),
  register: (data) => api.post('/auth/register', data),
  getMe: () => api.get('/auth/me'),
  updateProfile: (data) => api.put('/auth/profile', data),
};

export const documentApi = {
  getDocuments: (params) => api.get('/documents', { params }),
  getDocument: (id) => api.get(`/documents/${id}`),
  uploadDocument: (formData) =>
    api.post('/documents/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    }),
  updateDocument: (id, data) => api.put(`/documents/${id}`, data),
  deleteDocument: (id) => api.delete(`/documents/${id}`),
  reprocessDocument: (id) => api.post(`/documents/${id}/reprocess`),
};

export const chatApi = {
  sendMessage: sendChatMessage,
  getConversations: () => api.get('/chat/conversations'),
  getConversation: (id) => api.get(`/chat/conversations/${id}`),
  deleteConversation: (id) => api.delete(`/chat/conversations/${id}`),
};

export const feedbackApi = {
  submitFeedback: (data) => api.post('/feedback', data),
};

export const adminApi = {
  getDashboardStats: () => api.get('/admin/dashboard'),
  getAdminDocuments: (params) => api.get('/admin/documents', { params }),
};

export const healthApi = {
  check: () => api.get('/health'),
};

export default api;
