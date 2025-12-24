# Addition Learning App - Full-Stack Web Application

A comprehensive, interactive web application for teaching addition to Kindergarten and First Grade students. Built with Next.js, Django REST Framework, and PostgreSQL.

## 🎯 Project Overview

This application implements the functional specification for a research-backed addition learning platform featuring:

- **Interactive Learning Modules** - Progressive curriculum from number foundations to multi-digit addition
- **Virtual Manipulatives** - Ten frames, number lines, counters, and more
- **Gamification** - Points, badges, rewards, and progress tracking
- **Mental Math Strategies** - Make-a-ten, doubles, decomposition, and more
- **Multi-Role Support** - Students, teachers, parents, and administrators
- **Real-time Progress Tracking** - Comprehensive analytics and reporting

## 🏗️ Architecture

### Frontend (Next.js 14)
- **Framework**: Next.js 14 with App Router
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **State Management**: Zustand
- **Animations**: Framer Motion
- **HTTP Client**: Axios

### Backend (Django)
- **Framework**: Django 4.2 with Django REST Framework
- **Database**: PostgreSQL
- **Authentication**: JWT (Simple JWT)
- **Real-time**: Django Channels with Redis

### Infrastructure
- **Database**: PostgreSQL 15
- **Cache**: Redis
- **Containerization**: Docker & Docker Compose

## 📁 Project Structure

```
addition-learning-app/
├── backend/
│   ├── addition_learning/      # Django project settings
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── api/                    # Main API app
│   │   ├── models.py           # Database models
│   │   ├── serializers.py      # DRF serializers
│   │   ├── views.py            # API endpoints
│   │   └── admin.py            # Django admin
│   ├── requirements.txt
│   └── manage.py
├── frontend/
│   ├── src/
│   │   ├── app/                # Next.js pages
│   │   │   ├── page.tsx        # Home page
│   │   │   ├── login/          # Login page
│   │   │   ├── register/       # Registration page
│   │   │   └── dashboard/      # Student dashboard
│   │   ├── components/         # React components
│   │   │   ├── TenFrame.tsx    # Ten Frame component
│   │   │   └── AuthProvider.tsx
│   │   ├── lib/
│   │   │   └── api.ts          # API client
│   │   └── store/
│   │       └── index.ts        # Zustand stores
│   ├── package.json
│   ├── tsconfig.json
│   └── tailwind.config.js
├── docker-compose.yml
└── README.md
```

## 🚀 Quick Start

### Prerequisites

- Node.js 18+ and npm
- Python 3.11+
- PostgreSQL 15+
- Redis (optional, for real-time features)
- Docker & Docker Compose (recommended)

### Option 1: Docker Setup (Recommended)

1. **Clone the repository**
```bash
cd addition-learning-app
```

2. **Create environment file**
```bash
# Create .env file in backend directory
cat > backend/.env << EOF
DEBUG=True
SECRET_KEY=your-secret-key-here-change-in-production
DB_NAME=addition_learning_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=db
DB_PORT=5432
REDIS_HOST=redis
ALLOWED_HOSTS=localhost,127.0.0.1
EOF
```

3. **Start with Docker Compose**
```bash
docker-compose up -d
```

4. **Run migrations**
```bash
docker-compose exec backend python manage.py migrate
docker-compose exec backend python manage.py createsuperuser
```

5. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/api
- Django Admin: http://localhost:8000/admin

### Option 2: Manual Setup

#### Backend Setup

1. **Navigate to backend directory**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Setup PostgreSQL database**
```sql
CREATE DATABASE addition_learning_db;
CREATE USER postgres WITH PASSWORD 'postgres';
GRANT ALL PRIVILEGES ON DATABASE addition_learning_db TO postgres;
```

5. **Create .env file**
```bash
DEBUG=True
SECRET_KEY=your-secret-key-here
DB_NAME=addition_learning_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
REDIS_HOST=localhost
ALLOWED_HOSTS=localhost,127.0.0.1
```

6. **Run migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

7. **Create superuser**
```bash
python manage.py createsuperuser
```

8. **Start development server**
```bash
python manage.py runserver
```

#### Frontend Setup

1. **Navigate to frontend directory**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Create .env.local file**
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

4. **Start development server**
```bash
npm run dev
```

5. **Access the application**
- Open http://localhost:3000 in your browser

## 📚 API Documentation

### Authentication Endpoints

```
POST   /api/auth/register/      - User registration
POST   /api/auth/login/         - User login (returns JWT tokens)
POST   /api/auth/refresh/       - Refresh JWT token
```

### User Endpoints

```
GET    /api/users/              - List users
GET    /api/users/me/           - Get current user
PUT    /api/users/update_profile/ - Update user profile
```

### Module Endpoints

```
GET    /api/modules/            - List all modules
GET    /api/modules/{id}/       - Get module details
POST   /api/modules/{id}/start/ - Start a module (student)
```

### Activity Endpoints

```
GET    /api/activities/         - List activities
GET    /api/activities/{id}/    - Get activity details
POST   /api/activities/{id}/start_attempt/ - Start activity attempt
POST   /api/activities/{id}/submit_attempt/ - Submit activity attempt
```

### Progress Endpoints

```
GET    /api/progress/           - Get student progress
GET    /api/progress/dashboard/ - Get dashboard data
```

### Badge & Reward Endpoints

```
GET    /api/badges/             - List all badges
GET    /api/student-badges/     - Get student's earned badges
GET    /api/rewards/            - List available rewards
```

## 🎮 Key Features

### For Students

- **Interactive Dashboard** - View progress, points, streaks, and badges
- **Learning Modules** - Progressive curriculum with 9 comprehensive modules
- **Interactive Activities** - Virtual manipulatives, games, and exercises
- **Real-time Feedback** - Instant feedback on answers with explanations
- **Gamification** - Earn points, badges, and rewards
- **Progress Tracking** - Visual progress indicators for each module

### For Teachers

- **Class Management** - Create and manage classes
- **Student Monitoring** - Track individual student progress
- **Assignment Creation** - Assign modules and activities
- **Performance Reports** - Detailed analytics and reports
- **Differentiation Tools** - Adjust difficulty levels

### For Parents

- **Progress Monitoring** - View child's progress and achievements
- **Activity Recommendations** - Suggested home activities
- **Communication** - Messages from teachers
- **Milestone Notifications** - Alerts for achievements

## 🎨 Learning Modules (MVP Includes Module 1 & 2)

1. **Module 1: Number Foundations** ✅ MVP
   - Number recognition (0-20)
   - Subitizing
   - One-to-one correspondence
   - Even/odd numbers
   - Skip counting

2. **Module 2: Introduction to Addition** ✅ MVP
   - Addition concept with manipulatives
   - Part-part-whole relationships
   - Number bonds to 10
   - Basic addition notation

3. **Module 3-9**: Additional modules to be implemented

## 🧪 Testing

### Backend Tests
```bash
cd backend
python manage.py test
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 🔒 Security Considerations

- JWT authentication with refresh tokens
- CORS configuration for cross-origin requests
- Password hashing with Django's built-in system
- HTTPS required in production
- Input validation and sanitization
- SQL injection prevention through ORM
- XSS protection
- CSRF protection

## 📊 Database Models

### Core Models
- **User** - Extended user model with role support
- **StudentProfile** - Student-specific data
- **Module** - Learning modules
- **Lesson** - Individual lessons within modules
- **Activity** - Interactive activities
- **Question** - Questions for activities

### Progress Tracking
- **StudentModuleProgress** - Module completion tracking
- **StudentActivityAttempt** - Individual attempt records

### Gamification
- **Badge** - Achievement badges
- **StudentBadge** - Earned badges
- **Reward** - Virtual rewards
- **StudentReward** - Collected rewards

### Classroom
- **Class** - Teacher's classes
- **Assignment** - Module/activity assignments

## 🚀 Deployment

### Production Considerations

1. **Environment Variables**
   - Set `DEBUG=False`
   - Use strong `SECRET_KEY`
   - Configure production database
   - Set proper `ALLOWED_HOSTS`

2. **Static Files**
```bash
python manage.py collectstatic
```

3. **Database Migrations**
```bash
python manage.py migrate
```

4. **Frontend Build**
```bash
cd frontend
npm run build
```

### Deployment Platforms

- **Frontend**: Vercel, Netlify, AWS Amplify
- **Backend**: Heroku, AWS EC2, Digital Ocean, Railway
- **Database**: AWS RDS, Heroku Postgres, Railway

## 🤝 Contributing

This is an MVP implementation. Future contributions welcome for:

- Additional learning modules (3-9)
- More interactive activities
- Advanced gamification features
- Real-time collaboration
- Mobile app (React Native)
- Advanced analytics
- AI-powered personalization

## 📝 License

This project is for educational purposes.

## 👥 Team

Built as an MVP based on comprehensive functional specifications for teaching addition to early elementary students.

## 📞 Support

For issues and questions:
- Check the documentation
- Review the functional specification
- Contact: support@example.com

---

**Note**: This is an MVP (Minimum Viable Product) implementation demonstrating core functionality. Full implementation of all 9 modules and advanced features would require additional development time.
