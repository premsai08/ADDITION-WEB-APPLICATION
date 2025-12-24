from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth import get_user_model
from django.db.models import Q, Count, Avg, Sum
from django.utils import timezone
from datetime import timedelta
from .models import (
    StudentProfile, Module, Lesson, Activity, Question,
    StudentModuleProgress, StudentActivityAttempt, Badge,
    StudentBadge, Reward, StudentReward, Class, Assignment
)
from .serializers import (
    UserSerializer, RegisterSerializer, StudentProfileSerializer,
    ModuleSerializer, LessonSerializer, ActivitySerializer,
    QuestionSerializer, StudentModuleProgressSerializer,
    StudentActivityAttemptSerializer, BadgeSerializer,
    StudentBadgeSerializer, RewardSerializer, StudentRewardSerializer,
    ClassSerializer, AssignmentSerializer, StudentDashboardSerializer
)

User = get_user_model()


class RegisterViewSet(viewsets.GenericViewSet):
    """User registration endpoint"""
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]
    
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({
                'user': UserSerializer(user).data,
                'message': 'User registered successfully'
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserViewSet(viewsets.ModelViewSet):
    """User management viewset"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        """Get current user profile"""
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)
    
    @action(detail=False, methods=['put', 'patch'])
    def update_profile(self, request):
        """Update current user profile"""
        serializer = self.get_serializer(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ModuleViewSet(viewsets.ReadOnlyModelViewSet):
    """Module management viewset"""
    queryset = Module.objects.filter(is_active=True)
    serializer_class = ModuleSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        grade_level = self.request.query_params.get('grade_level', None)
        if grade_level:
            queryset = queryset.filter(grade_level__icontains=grade_level)
        return queryset
    
    @action(detail=True, methods=['post'])
    def start(self, request, pk=None):
        """Start a module for the current student"""
        module = self.get_object()
        if request.user.role != 'student':
            return Response({'error': 'Only students can start modules'}, 
                          status=status.HTTP_403_FORBIDDEN)
        
        progress, created = StudentModuleProgress.objects.get_or_create(
            student=request.user,
            module=module,
            defaults={'status': 'in_progress', 'started_at': timezone.now()}
        )
        
        if not created and progress.status == 'not_started':
            progress.status = 'in_progress'
            progress.started_at = timezone.now()
            progress.save()
        
        serializer = StudentModuleProgressSerializer(progress)
        return Response(serializer.data)


class LessonViewSet(viewsets.ReadOnlyModelViewSet):
    """Lesson management viewset"""
    queryset = Lesson.objects.filter(is_active=True)
    serializer_class = LessonSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        module_id = self.request.query_params.get('module', None)
        if module_id:
            queryset = queryset.filter(module_id=module_id)
        return queryset


class ActivityViewSet(viewsets.ReadOnlyModelViewSet):
    """Activity management viewset"""
    queryset = Activity.objects.filter(is_active=True)
    serializer_class = ActivitySerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        lesson_id = self.request.query_params.get('lesson', None)
        if lesson_id:
            queryset = queryset.filter(lesson_id=lesson_id)
        return queryset
    
    @action(detail=True, methods=['post'])
    def start_attempt(self, request, pk=None):
        """Start a new activity attempt"""
        activity = self.get_object()
        if request.user.role != 'student':
            return Response({'error': 'Only students can attempt activities'}, 
                          status=status.HTTP_403_FORBIDDEN)
        
        attempt = StudentActivityAttempt.objects.create(
            student=request.user,
            activity=activity
        )
        
        serializer = StudentActivityAttemptSerializer(attempt)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['post'])
    def submit_attempt(self, request, pk=None):
        """Submit an activity attempt"""
        activity = self.get_object()
        attempt_id = request.data.get('attempt_id')
        responses = request.data.get('responses', [])
        strategies_used = request.data.get('strategies_used', [])
        
        try:
            attempt = StudentActivityAttempt.objects.get(
                id=attempt_id,
                student=request.user,
                activity=activity
            )
        except StudentActivityAttempt.DoesNotExist:
            return Response({'error': 'Attempt not found'}, 
                          status=status.HTTP_404_NOT_FOUND)
        
        # Calculate score
        questions = activity.questions.all()
        correct_count = 0
        for response in responses:
            question_id = response.get('question_id')
            user_answer = response.get('answer')
            try:
                question = questions.get(id=question_id)
                if str(question.correct_answer) == str(user_answer):
                    correct_count += 1
            except Question.DoesNotExist:
                continue
        
        total_questions = questions.count()
        score = (correct_count / total_questions * 100) if total_questions > 0 else 0
        
        # Calculate points earned
        points_earned = int(activity.points_possible * (score / 100))
        
        # Update attempt
        attempt.completed_at = timezone.now()
        attempt.time_spent_seconds = int((timezone.now() - attempt.started_at).total_seconds())
        attempt.score = score
        attempt.points_earned = points_earned
        attempt.is_completed = True
        attempt.responses = responses
        attempt.strategies_used = strategies_used
        attempt.save()
        
        # Update student points
        profile = request.user.student_profile
        profile.total_points += points_earned
        profile.last_activity_date = timezone.now().date()
        
        # Update streak
        if profile.last_activity_date == timezone.now().date() - timedelta(days=1):
            profile.current_streak += 1
        elif profile.last_activity_date < timezone.now().date() - timedelta(days=1):
            profile.current_streak = 1
        
        if profile.current_streak > profile.longest_streak:
            profile.longest_streak = profile.current_streak
        
        profile.save()
        
        # Check for badge unlocks
        self._check_and_award_badges(request.user, attempt)
        
        serializer = StudentActivityAttemptSerializer(attempt)
        return Response({
            'attempt': serializer.data,
            'points_earned': points_earned,
            'total_points': profile.total_points,
            'new_badges': []  # TODO: Return newly earned badges
        })
    
    def _check_and_award_badges(self, student, attempt):
        """Check and award badges based on performance"""
        # Check for accuracy badge (90%+)
        if attempt.score >= 90:
            try:
                badge = Badge.objects.get(badge_type='accuracy', criteria__threshold=90)
                StudentBadge.objects.get_or_create(student=student, badge=badge)
            except Badge.DoesNotExist:
                pass
        
        # Check for streak badges
        profile = student.student_profile
        if profile.current_streak >= 7:
            try:
                badge = Badge.objects.get(badge_type='streak', criteria__days=7)
                StudentBadge.objects.get_or_create(student=student, badge=badge)
            except Badge.DoesNotExist:
                pass


class StudentProgressViewSet(viewsets.ReadOnlyModelViewSet):
    """Student progress tracking viewset"""
    queryset = StudentModuleProgress.objects.all()
    serializer_class = StudentModuleProgressSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        if self.request.user.role == 'student':
            return self.queryset.filter(student=self.request.user)
        elif self.request.user.role == 'teacher':
            # Teachers can see their students' progress
            return self.queryset.filter(student__student_profile__teacher=self.request.user)
        return self.queryset.none()
    
    @action(detail=False, methods=['get'])
    def dashboard(self, request):
        """Get comprehensive dashboard data for student"""
        if request.user.role != 'student':
            return Response({'error': 'Only students have dashboards'}, 
                          status=status.HTTP_403_FORBIDDEN)
        
        # Get student profile
        try:
            profile = request.user.student_profile
        except StudentProfile.DoesNotExist:
            profile = StudentProfile.objects.create(user=request.user)
        
        # Get active modules
        active_modules = Module.objects.filter(
            is_active=True,
            grade_level__icontains=request.user.grade_level or 'K'
        )[:5]
        
        # Get recent attempts
        recent_attempts = StudentActivityAttempt.objects.filter(
            student=request.user
        ).order_by('-started_at')[:10]
        
        # Get earned badges
        earned_badges = StudentBadge.objects.filter(
            student=request.user
        ).order_by('-earned_at')[:10]
        
        # Get progress summary
        modules_completed = StudentModuleProgress.objects.filter(
            student=request.user,
            status='completed'
        ).count()
        
        dashboard_data = {
            'user': request.user,
            'profile': profile,
            'active_modules': active_modules,
            'recent_attempts': recent_attempts,
            'earned_badges': earned_badges,
            'total_points': profile.total_points,
            'modules_completed': modules_completed,
            'current_streak': profile.current_streak,
        }
        
        serializer = StudentDashboardSerializer(dashboard_data)
        return Response(serializer.data)


class BadgeViewSet(viewsets.ReadOnlyModelViewSet):
    """Badge management viewset"""
    queryset = Badge.objects.filter(is_active=True)
    serializer_class = BadgeSerializer
    permission_classes = [permissions.IsAuthenticated]


class StudentBadgeViewSet(viewsets.ReadOnlyModelViewSet):
    """Student earned badges viewset"""
    queryset = StudentBadge.objects.all()
    serializer_class = StudentBadgeSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        if self.request.user.role == 'student':
            return self.queryset.filter(student=self.request.user)
        return self.queryset.none()


class RewardViewSet(viewsets.ReadOnlyModelViewSet):
    """Reward management viewset"""
    queryset = Reward.objects.filter(is_active=True)
    serializer_class = RewardSerializer
    permission_classes = [permissions.IsAuthenticated]


class ClassViewSet(viewsets.ModelViewSet):
    """Class management viewset for teachers"""
    queryset = Class.objects.filter(is_active=True)
    serializer_class = ClassSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        if self.request.user.role == 'teacher':
            return self.queryset.filter(teacher=self.request.user)
        return self.queryset.none()
    
    def perform_create(self, serializer):
        serializer.save(teacher=self.request.user)


class AssignmentViewSet(viewsets.ModelViewSet):
    """Assignment management viewset for teachers"""
    queryset = Assignment.objects.filter(is_active=True)
    serializer_class = AssignmentSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        if self.request.user.role == 'teacher':
            return self.queryset.filter(teacher=self.request.user)
        elif self.request.user.role == 'student':
            # Students see assignments for their classes
            return self.queryset.filter(class_group__students=self.request.user)
        return self.queryset.none()
    
    def perform_create(self, serializer):
        serializer.save(teacher=self.request.user)
