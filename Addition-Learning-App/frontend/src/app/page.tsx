'use client';

import { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useAuthStore } from '@/store';
import Link from 'next/link';
import { Sparkles, Trophy, Target, Users } from 'lucide-react';

export default function HomePage() {
  const router = useRouter();
  const { isAuthenticated, isLoading, user } = useAuthStore();

  useEffect(() => {
    if (!isLoading && isAuthenticated) {
      if (user?.role === 'student') {
        router.push('/dashboard');
      } else if (user?.role === 'teacher') {
        router.push('/teacher/dashboard');
      }
    }
  }, [isAuthenticated, isLoading, user, router]);

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-purple-400 via-pink-400 to-blue-400">
        <div className="text-center">
          <div className="w-20 h-20 border-4 border-white border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
          <p className="text-white text-2xl font-bold">Loading...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-400 via-pink-400 to-blue-400">
      {/* Hero Section */}
      <div className="container mx-auto px-4 py-16">
        <div className="text-center mb-16">
          <h1 className="text-6xl md:text-8xl font-extrabold text-white mb-6 drop-shadow-lg">
            <span className="inline-block animate-bounce-slow">🎓</span>
            {' '}Addition Learning{' '}
            <span className="inline-block animate-bounce-slow">✨</span>
          </h1>
          <p className="text-2xl md:text-3xl text-white font-semibold mb-8 drop-shadow">
            Fun & Interactive Math for Kids!
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center items-center">
            <Link
              href="/login"
              className="btn-primary text-xl px-8 py-4 transform hover:scale-110 transition-all"
            >
              🚀 Start Learning
            </Link>
            <Link
              href="/register"
              className="bg-white text-purple-600 font-bold text-xl px-8 py-4 rounded-xl shadow-lg hover:shadow-xl transform hover:scale-110 transition-all"
            >
              📝 Sign Up Free
            </Link>
          </div>
        </div>

        {/* Features */}
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8 mb-16">
          <div className="card-interactive bg-white text-center">
            <div className="text-6xl mb-4">🎮</div>
            <h3 className="text-2xl font-bold text-purple-600 mb-2">Fun Games</h3>
            <p className="text-gray-600">
              Learn through interactive games and activities
            </p>
          </div>

          <div className="card-interactive bg-white text-center">
            <div className="text-6xl mb-4">🏆</div>
            <h3 className="text-2xl font-bold text-purple-600 mb-2">Earn Rewards</h3>
            <p className="text-gray-600">
              Collect badges and points as you learn
            </p>
          </div>

          <div className="card-interactive bg-white text-center">
            <div className="text-6xl mb-4">📊</div>
            <h3 className="text-2xl font-bold text-purple-600 mb-2">Track Progress</h3>
            <p className="text-gray-600">
              See your improvement with detailed reports
            </p>
          </div>

          <div className="card-interactive bg-white text-center">
            <div className="text-6xl mb-4">👨‍🏫</div>
            <h3 className="text-2xl font-bold text-purple-600 mb-2">Expert Designed</h3>
            <p className="text-gray-600">
              Research-backed learning strategies
            </p>
          </div>
        </div>

        {/* Learning Modules Preview */}
        <div className="bg-white rounded-3xl shadow-2xl p-8 mb-16">
          <h2 className="text-4xl font-bold text-center text-purple-600 mb-8">
            What You'll Learn 📚
          </h2>
          <div className="grid md:grid-cols-3 gap-6">
            <div className="border-4 border-purple-200 rounded-2xl p-6 hover:border-purple-400 transition-all">
              <div className="text-5xl mb-4">🔢</div>
              <h3 className="text-xl font-bold text-purple-600 mb-2">Number Basics</h3>
              <p className="text-gray-600">
                Learn to recognize numbers, count, and understand quantities
              </p>
            </div>

            <div className="border-4 border-pink-200 rounded-2xl p-6 hover:border-pink-400 transition-all">
              <div className="text-5xl mb-4">➕</div>
              <h3 className="text-xl font-bold text-pink-600 mb-2">Addition Skills</h3>
              <p className="text-gray-600">
                Master addition strategies from single digits to multi-digit numbers
              </p>
            </div>

            <div className="border-4 border-blue-200 rounded-2xl p-6 hover:border-blue-400 transition-all">
              <div className="text-5xl mb-4">🧠</div>
              <h3 className="text-xl font-bold text-blue-600 mb-2">Mental Math</h3>
              <p className="text-gray-600">
                Learn smart strategies to solve problems in your head
              </p>
            </div>
          </div>
        </div>

        {/* CTA Section */}
        <div className="bg-gradient-to-r from-purple-600 to-pink-600 rounded-3xl shadow-2xl p-12 text-center text-white">
          <h2 className="text-4xl md:text-5xl font-bold mb-6">
            Ready to Become a Math Star? 🌟
          </h2>
          <p className="text-xl md:text-2xl mb-8">
            Join thousands of students learning addition the fun way!
          </p>
          <Link
            href="/register"
            className="bg-white text-purple-600 font-bold text-2xl px-12 py-5 rounded-xl shadow-lg hover:shadow-xl transform hover:scale-110 transition-all inline-block"
          >
            Get Started Now - It's Free! 🎉
          </Link>
        </div>
      </div>

      {/* Footer */}
      <footer className="bg-purple-900 text-white py-8">
        <div className="container mx-auto px-4 text-center">
          <p className="text-lg">
            © 2025 Addition Learning App. Made with ❤️ for young learners.
          </p>
        </div>
      </footer>
    </div>
  );
}
