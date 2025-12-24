import axios, { AxiosInstance, AxiosResponse, AxiosError } from 'axios';
import Cookies from 'js-cookie';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';

class APIClient {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: API_BASE_URL,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Request interceptor to add auth token
    this.client.interceptors.request.use(
      (config) => {
        const token = Cookies.get('access_token');
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => {
        return Promise.reject(error);
      }
    );

    // Response interceptor to handle token refresh
    this.client.interceptors.response.use(
      (response) => response,
      async (error: AxiosError) => {
        const originalRequest = error.config as any;

        if (error.response?.status === 401 && !originalRequest._retry) {
          originalRequest._retry = true;

          try {
            const refreshToken = Cookies.get('refresh_token');
            if (refreshToken) {
              const response = await axios.post(`${API_BASE_URL}/auth/refresh/`, {
                refresh: refreshToken,
              });

              const { access } = response.data;
              Cookies.set('access_token', access);

              originalRequest.headers.Authorization = `Bearer ${access}`;
              return this.client(originalRequest);
            }
          } catch (refreshError) {
            // Refresh token failed, logout user
            Cookies.remove('access_token');
            Cookies.remove('refresh_token');
            window.location.href = '/login';
            return Promise.reject(refreshError);
          }
        }

        return Promise.reject(error);
      }
    );
  }

  // Auth endpoints
  async register(userData: any) {
    const response = await this.client.post('/auth/register/', userData);
    return response.data;
  }

  async login(username: string, password: string) {
    const response = await this.client.post('/auth/login/', {
      username,
      password,
    });
    
    const { access, refresh } = response.data;
    Cookies.set('access_token', access);
    Cookies.set('refresh_token', refresh);
    
    return response.data;
  }

  async logout() {
    Cookies.remove('access_token');
    Cookies.remove('refresh_token');
  }

  // User endpoints
  async getCurrentUser() {
    const response = await this.client.get('/users/me/');
    return response.data;
  }

  async updateProfile(data: any) {
    const response = await this.client.patch('/users/update_profile/', data);
    return response.data;
  }

  // Module endpoints
  async getModules(params?: any) {
    const response = await this.client.get('/modules/', { params });
    return response.data;
  }

  async getModule(id: string) {
    const response = await this.client.get(`/modules/${id}/`);
    return response.data;
  }

  async startModule(id: string) {
    const response = await this.client.post(`/modules/${id}/start/`);
    return response.data;
  }

  // Lesson endpoints
  async getLessons(moduleId?: string) {
    const params = moduleId ? { module: moduleId } : {};
    const response = await this.client.get('/lessons/', { params });
    return response.data;
  }

  async getLesson(id: string) {
    const response = await this.client.get(`/lessons/${id}/`);
    return response.data;
  }

  // Activity endpoints
  async getActivities(lessonId?: string) {
    const params = lessonId ? { lesson: lessonId } : {};
    const response = await this.client.get('/activities/', { params });
    return response.data;
  }

  async getActivity(id: string) {
    const response = await this.client.get(`/activities/${id}/`);
    return response.data;
  }

  async startActivityAttempt(activityId: string) {
    const response = await this.client.post(`/activities/${activityId}/start_attempt/`);
    return response.data;
  }

  async submitActivityAttempt(activityId: string, data: any) {
    const response = await this.client.post(`/activities/${activityId}/submit_attempt/`, data);
    return response.data;
  }

  // Progress endpoints
  async getStudentDashboard() {
    const response = await this.client.get('/progress/dashboard/');
    return response.data;
  }

  async getModuleProgress() {
    const response = await this.client.get('/progress/');
    return response.data;
  }

  // Badge endpoints
  async getBadges() {
    const response = await this.client.get('/badges/');
    return response.data;
  }

  async getStudentBadges() {
    const response = await this.client.get('/student-badges/');
    return response.data;
  }

  // Reward endpoints
  async getRewards() {
    const response = await this.client.get('/rewards/');
    return response.data;
  }

  // Class endpoints (for teachers)
  async getClasses() {
    const response = await this.client.get('/classes/');
    return response.data;
  }

  async createClass(data: any) {
    const response = await this.client.post('/classes/', data);
    return response.data;
  }

  // Assignment endpoints
  async getAssignments() {
    const response = await this.client.get('/assignments/');
    return response.data;
  }

  async createAssignment(data: any) {
    const response = await this.client.post('/assignments/', data);
    return response.data;
  }
}

export const api = new APIClient();
export default api;
