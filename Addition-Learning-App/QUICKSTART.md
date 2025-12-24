# 🚀 Quick Start Guide - Addition Learning App

Get your Addition Learning App running in 10 minutes!

## ⚡ Fastest Way to Start (Using Docker)

### Prerequisites
- Docker Desktop installed
- Git (to clone/download project)

### Steps

1. **Navigate to project directory**
```bash
cd addition-learning-app
```

2. **Start all services**
```bash
docker-compose up -d
```

3. **Wait for services to start** (about 30-60 seconds)

4. **Run database migrations**
```bash
docker-compose exec backend python manage.py migrate
```

5. **Create admin user**
```bash
docker-compose exec backend python manage.py createsuperuser
```
Follow the prompts to create your admin account.

6. **Load sample data (optional)**
```bash
docker-compose exec backend python manage.py shell < backend/seed_data.py
```

7. **Access the application**
- 🌐 Frontend: http://localhost:3000
- 🔧 Backend API: http://localhost:8000/api
- 👨‍💼 Admin Panel: http://localhost:8000/admin

### Stop the services
```bash
docker-compose down
```

## 🛠️ Manual Setup (Without Docker)

### Backend Setup

1. **Install Python 3.11+** (if not installed)

2. **Navigate to backend**
```bash
cd backend
```

3. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

5. **Set up PostgreSQL**
   - Install PostgreSQL 15+
   - Create database:
```sql
CREATE DATABASE addition_learning_db;
CREATE USER postgres WITH PASSWORD 'postgres';
GRANT ALL PRIVILEGES ON DATABASE addition_learning_db TO postgres;
```

6. **Create .env file**
```bash
cat > .env << EOF
DEBUG=True
SECRET_KEY=change-this-to-something-secure-in-production
DB_NAME=addition_learning_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
REDIS_HOST=localhost
ALLOWED_HOSTS=localhost,127.0.0.1
EOF
```

7. **Run migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

8. **Create superuser**
```bash
python manage.py createsuperuser
```

9. **Load sample data**
```bash
python manage.py shell < seed_data.py
```

10. **Start server**
```bash
python manage.py runserver
```

Backend is now running at http://localhost:8000

### Frontend Setup

1. **Install Node.js 18+** (if not installed)

2. **Navigate to frontend in a new terminal**
```bash
cd frontend
```

3. **Install dependencies**
```bash
npm install
```

4. **Create .env.local file**
```bash
echo "NEXT_PUBLIC_API_URL=http://localhost:8000/api" > .env.local
```

5. **Start development server**
```bash
npm run dev
```

Frontend is now running at http://localhost:3000

## 🎯 First Steps After Setup

### 1. Test the Application

Visit http://localhost:3000 and:
- Click "Sign Up Free" to create a student account
- Fill in the registration form
- Login with your credentials
- Explore the dashboard

### 2. Access Admin Panel

Visit http://localhost:8000/admin:
- Login with the superuser credentials you created
- Explore modules, lessons, activities
- View user accounts and progress

### 3. Create Test Users

You can create additional test users:

**Student Account:**
- Username: student1
- Password: testpass123
- Role: Student
- Grade: K

**Teacher Account:**
- Username: teacher1
- Password: testpass123
- Role: Teacher

## 🔍 Troubleshooting

### Port Already in Use

If you see "port already in use" errors:

**Option 1: Stop the conflicting service**
```bash
# Find process on port 8000
lsof -ti:8000 | xargs kill -9

# Find process on port 3000
lsof -ti:3000 | xargs kill -9
```

**Option 2: Change ports**
- Backend: In docker-compose.yml, change "8000:8000" to "8001:8000"
- Frontend: In docker-compose.yml, change "3000:3000" to "3001:3000"

### Database Connection Issues

If backend can't connect to database:
1. Ensure PostgreSQL is running
2. Check database credentials in .env
3. Verify database exists: `psql -l`

### Module Not Found Errors

If you see import errors:
```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Docker Issues

If Docker services won't start:
```bash
# Stop all containers
docker-compose down

# Remove volumes (⚠️ This deletes database data)
docker-compose down -v

# Rebuild containers
docker-compose build --no-cache

# Start fresh
docker-compose up -d
```

## 📚 Next Steps

1. **Explore the Functional Specification**
   - Read the detailed spec document to understand all features
   - Review the learning progression (9 modules)

2. **Customize the Application**
   - Add your own modules and lessons via admin panel
   - Customize colors and branding in Tailwind config
   - Add more activities and questions

3. **Development**
   - Add remaining modules (3-9)
   - Implement additional activity types
   - Enhance gamification features
   - Add real-time features with WebSockets

4. **Deployment**
   - Review deployment section in README.md
   - Choose hosting platform
   - Set up production database
   - Configure environment variables

## 💡 Tips

- **Auto-reload**: Both backend and frontend auto-reload when you make changes
- **API Testing**: Use http://localhost:8000/api/ to explore API endpoints
- **Database Viewer**: Use pgAdmin or DBeaver to view PostgreSQL database
- **React DevTools**: Install React DevTools browser extension for debugging

## 🆘 Need Help?

- Check the main README.md for detailed documentation
- Review API endpoints at http://localhost:8000/api/
- Check Docker logs: `docker-compose logs -f`
- Backend logs: Look for errors in terminal running Django
- Frontend logs: Check browser console (F12)

## ✅ Verification Checklist

After setup, verify everything works:

- [ ] Backend API accessible at http://localhost:8000/api/
- [ ] Frontend loads at http://localhost:3000
- [ ] Can register a new user
- [ ] Can login successfully
- [ ] Dashboard shows modules
- [ ] Admin panel accessible
- [ ] Database has sample data

---

**🎉 Congratulations! Your Addition Learning App is now running!**

Start by creating a student account and exploring the modules!
