import { create } from 'zustand';
import { api } from '@/lib/api';
import toast from 'react-hot-toast';

interface User {
  id: string;
  username: string;
  email: string;
  first_name: string;
  last_name: string;
  role: 'student' | 'teacher' | 'parent' | 'admin';
  avatar_color: string;
  grade_level?: string;
}

interface StudentProfile {
  user: User;
  parent?: User;
  teacher?: User;
  mascot_customization: any;
  total_points: number;
  current_streak: number;
  longest_streak: number;
}

interface AuthState {
  user: User | null;
  profile: StudentProfile | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (username: string, password: string) => Promise<void>;
  register: (userData: any) => Promise<void>;
  logout: () => void;
  fetchUser: () => Promise<void>;
}

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  profile: null,
  isAuthenticated: false,
  isLoading: true,

  login: async (username: string, password: string) => {
    try {
      await api.login(username, password);
      const user = await api.getCurrentUser();
      set({ user, isAuthenticated: true });
      toast.success('Login successful!');
    } catch (error: any) {
      toast.error(error.response?.data?.detail || 'Login failed');
      throw error;
    }
  },

  register: async (userData: any) => {
    try {
      await api.register(userData);
      toast.success('Registration successful! Please login.');
    } catch (error: any) {
      const errors = error.response?.data;
      if (errors) {
        Object.keys(errors).forEach((key) => {
          toast.error(`${key}: ${errors[key]}`);
        });
      } else {
        toast.error('Registration failed');
      }
      throw error;
    }
  },

  logout: () => {
    api.logout();
    set({ user: null, profile: null, isAuthenticated: false });
    toast.success('Logged out successfully');
  },

  fetchUser: async () => {
    try {
      const user = await api.getCurrentUser();
      set({ user, isAuthenticated: true, isLoading: false });
    } catch (error) {
      set({ user: null, isAuthenticated: false, isLoading: false });
    }
  },
}));

// Dashboard store
interface DashboardState {
  modules: any[];
  recentAttempts: any[];
  earnedBadges: any[];
  totalPoints: number;
  modulesCompleted: number;
  currentStreak: number;
  isLoading: boolean;
  fetchDashboard: () => Promise<void>;
}

export const useDashboardStore = create<DashboardState>((set) => ({
  modules: [],
  recentAttempts: [],
  earnedBadges: [],
  totalPoints: 0,
  modulesCompleted: 0,
  currentStreak: 0,
  isLoading: true,

  fetchDashboard: async () => {
    try {
      const data = await api.getStudentDashboard();
      set({
        modules: data.active_modules || [],
        recentAttempts: data.recent_attempts || [],
        earnedBadges: data.earned_badges || [],
        totalPoints: data.total_points || 0,
        modulesCompleted: data.modules_completed || 0,
        currentStreak: data.current_streak || 0,
        isLoading: false,
      });
    } catch (error) {
      console.error('Failed to fetch dashboard:', error);
      set({ isLoading: false });
    }
  },
}));

// Activity store
interface ActivityState {
  currentAttempt: any | null;
  responses: any[];
  strategiesUsed: string[];
  startAttempt: (activityId: string) => Promise<void>;
  addResponse: (questionId: string, answer: any) => void;
  addStrategy: (strategy: string) => void;
  submitAttempt: (activityId: string) => Promise<any>;
  reset: () => void;
}

export const useActivityStore = create<ActivityState>((set, get) => ({
  currentAttempt: null,
  responses: [],
  strategiesUsed: [],

  startAttempt: async (activityId: string) => {
    try {
      const attempt = await api.startActivityAttempt(activityId);
      set({ currentAttempt: attempt, responses: [], strategiesUsed: [] });
    } catch (error) {
      toast.error('Failed to start activity');
      throw error;
    }
  },

  addResponse: (questionId: string, answer: any) => {
    const { responses } = get();
    const existingIndex = responses.findIndex((r) => r.question_id === questionId);
    
    if (existingIndex >= 0) {
      // Update existing response
      const newResponses = [...responses];
      newResponses[existingIndex] = { question_id: questionId, answer };
      set({ responses: newResponses });
    } else {
      // Add new response
      set({ responses: [...responses, { question_id: questionId, answer }] });
    }
  },

  addStrategy: (strategy: string) => {
    const { strategiesUsed } = get();
    if (!strategiesUsed.includes(strategy)) {
      set({ strategiesUsed: [...strategiesUsed, strategy] });
    }
  },

  submitAttempt: async (activityId: string) => {
    const { currentAttempt, responses, strategiesUsed } = get();
    
    if (!currentAttempt) {
      toast.error('No active attempt');
      throw new Error('No active attempt');
    }

    try {
      const result = await api.submitActivityAttempt(activityId, {
        attempt_id: currentAttempt.id,
        responses,
        strategies_used: strategiesUsed,
      });
      
      toast.success(`Great job! You earned ${result.points_earned} points!`);
      return result;
    } catch (error) {
      toast.error('Failed to submit activity');
      throw error;
    }
  },

  reset: () => {
    set({ currentAttempt: null, responses: [], strategiesUsed: [] });
  },
}));
