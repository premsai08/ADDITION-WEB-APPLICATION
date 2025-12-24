'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { useAuthStore, useDashboardStore } from '@/store';
import Link from 'next/link';
import {
  Trophy, Target, Flame, Star, BookOpen,
  Award, LogOut, User, Settings
} from 'lucide-react';

export default function DashboardPage() {
  const router = useRouter();
  const { user, isAuthenticated, isLoading, logout } = useAuthStore();
  const {
    modules,
    totalPoints,
    currentStreak,
    modulesCompleted,
    earnedBadges,
    fetchDashboard,
    isLoading: dashboardLoading,
  } = useDashboardStore();

  useEffect(() => {
    if (!isLoading && !isAuthenticated) {
      router.push('/login');
    } else if (isAuthenticated && user?.role === 'student') {
      fetchDashboard();
    }
  }, [isAuthenticated, isLoading, user, router, fetchDashboard]);

  const handleLogout = () => {
    logout();
    router.push('/');
  };

  if (isLoading || dashboardLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-purple-100 to-pink-100">
        <div className="text-center">
          <div className="w-20 h-20 border-4 border-purple-600 border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
          <p className="text-purple-600 text-2xl font-bold">Loading your dashboard...</p>
        </div>
      </div>
    );
  }

  if (!isAuthenticated || user?.role !== 'student') {
    return null;
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-100 via-pink-50 to-blue-100">
      {/* Header */}
      <header className="bg-white shadow-md">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-4">
              <div
                className="w-12 h-12 rounded-full flex items-center justify-center text-2xl"
                style={{ backgroundColor: user.avatar_color }}
              >
                {user.first_name[0]}
              </div>
              <div>
                <h2 className="text-xl font-bold text-gray-800">
                  Welcome, {user.first_name}! 👋
                </h2>
                <p className="text-sm text-gray-600">Grade {user.grade_level}</p>
              </div>
            </div>

            <div className="flex items-center space-x-4">
              <button
                onClick={() => router.push('/settings')}
                className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
              >
                <Settings size={24} className="text-gray-600" />
              </button>
              <button
                onClick={handleLogout}
                className="flex items-center space-x-2 px-4 py-2 bg-red-500 hover:bg-red-600 text-white rounded-lg transition-colors"
              >
                <LogOut size={20} />
                <span>Logout</span>
              </button>
            </div>
          </div>
        </div>
      </header>

      <div className="container mx-auto px-4 py-8">
        {/* Stats Cards */}
        <div className="grid md:grid-cols-4 gap-6 mb-8">
          <div className="bg-gradient-to-br from-yellow-400 to-orange-500 rounded-2xl p-6 text-white shadow-lg">
            <div className="flex items-center justify-between mb-2">
              <Trophy size={32} />
              <span className="text-3xl font-bold">{totalPoints}</span>
            </div>
            <p className="text-lg font-semibold">Total Points</p>
          </div>

          <div className="bg-gradient-to-br from-blue-400 to-purple-500 rounded-2xl p-6 text-white shadow-lg">
            <div className="flex items-center justify-between mb-2">
              <Target size={32} />
              <span className="text-3xl font-bold">{modulesCompleted}</span>
            </div>
            <p className="text-lg font-semibold">Modules Completed</p>
          </div>

          <div className="bg-gradient-to-br from-red-400 to-pink-500 rounded-2xl p-6 text-white shadow-lg">
            <div className="flex items-center justify-between mb-2">
              <Flame size={32} />
              <span className="text-3xl font-bold">{currentStreak}</span>
            </div>
            <p className="text-lg font-semibold">Day Streak 🔥</p>
          </div>

          <div className="bg-gradient-to-br from-green-400 to-teal-500 rounded-2xl p-6 text-white shadow-lg">
            <div className="flex items-center justify-between mb-2">
              <Award size={32} />
              <span className="text-3xl font-bold">{earnedBadges.length}</span>
            </div>
            <p className="text-lg font-semibold">Badges Earned</p>
          </div>
        </div>

        {/* Learning Modules */}
        <div className="mb-8">
          <div className="flex items-center justify-between mb-6">
            <h2 className="text-3xl font-bold text-gray-800 flex items-center">
              <BookOpen className="mr-3" size={32} />
              Your Learning Modules
            </h2>
            <Link
              href="/modules"
              className="text-purple-600 hover:text-purple-700 font-semibold"
            >
              View All →
            </Link>
          </div>

          {modules.length === 0 ? (
            <div className="bg-white rounded-2xl shadow-lg p-12 text-center">
              <div className="text-6xl mb-4">📚</div>
              <h3 className="text-2xl font-bold text-gray-800 mb-2">
                No Modules Available Yet
              </h3>
              <p className="text-gray-600">
                Check back soon for exciting learning modules!
              </p>
            </div>
          ) : (
            <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
              {modules.slice(0, 6).map((module: any) => (
                <Link
                  key={module.id}
                  href={`/modules/${module.id}`}
                  className="card-interactive bg-white"
                >
                  <div className="flex items-start justify-between mb-4">
                    <div className="flex items-center space-x-3">
                      <div className="text-4xl">{module.icon}</div>
                      <div>
                        <h3 className="font-bold text-lg text-gray-800">
                          Module {module.number}
                        </h3>
                        <p className="text-sm text-gray-600">{module.title}</p>
                      </div>
                    </div>
                  </div>

                  <p className="text-gray-600 text-sm mb-4 line-clamp-2">
                    {module.description}
                  </p>

                  <div className="flex items-center justify-between">
                    <span className="badge-primary">
                      {module.lesson_count} lessons
                    </span>
                    {module.progress && (
                      <span className="text-sm font-semibold text-purple-600">
                        {Math.round(module.progress.progress_percentage)}% Complete
                      </span>
                    )}
                  </div>

                  {module.progress && module.progress.progress_percentage > 0 && (
                    <div className="mt-3">
                      <div className="w-full bg-gray-200 rounded-full h-2">
                        <div
                          className="bg-purple-600 h-2 rounded-full transition-all duration-300"
                          style={{ width: `${module.progress.progress_percentage}%` }}
                        ></div>
                      </div>
                    </div>
                  )}
                </Link>
              ))}
            </div>
          )}
        </div>

        {/* Recent Badges */}
        {earnedBadges.length > 0 && (
          <div className="mb-8">
            <h2 className="text-3xl font-bold text-gray-800 mb-6 flex items-center">
              <Star className="mr-3 text-yellow-500" size={32} />
              Recent Badges
            </h2>

            <div className="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-6 gap-4">
              {earnedBadges.slice(0, 6).map((studentBadge: any) => (
                <div
                  key={studentBadge.id}
                  className="bg-white rounded-xl p-4 shadow-lg text-center hover:scale-105 transition-transform"
                >
                  <div className="text-4xl mb-2">{studentBadge.badge.icon}</div>
                  <p className="text-sm font-semibold text-gray-800">
                    {studentBadge.badge.name}
                  </p>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Motivational Message */}
        <div className="bg-gradient-to-r from-purple-600 to-pink-600 rounded-2xl shadow-lg p-8 text-white text-center">
          <h3 className="text-3xl font-bold mb-3">Keep Up the Great Work! 🌟</h3>
          <p className="text-xl">
            You're doing amazing! Every day you learn something new, you become smarter! 🧠✨
          </p>
        </div>
      </div>
    </div>
  );
}
