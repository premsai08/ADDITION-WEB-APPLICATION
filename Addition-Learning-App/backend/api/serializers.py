from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import (
    StudentProfile, Module, Lesson, Activity, Question,
    StudentModuleProgress, StudentActivityAttempt, Badge,
    StudentBadge, Reward, StudentReward, Class, Assignment
)

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 
                  'role', 'avatar_color', 'date_of_birth', 'grade_level', 
                  'created_at']
        read_only_fields = ['id', 'created_at']


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})
    password2 = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2', 'first_name', 
                  'last_name', 'role', 'date_of_birth', 'grade_level']
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        
        # Create student profile if role is student
        if user.role == 'student':
            StudentProfile.objects.create(user=user)
        
        return user


class StudentProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = StudentProfile
        fields = '__all__'


class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = '__all__'


class ActivitySerializer(serializers.ModelSerializer):
    questions = QuestionSerializer(many=True, read_only=True)
    question_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Activity
        fields = '__all__'
    
    def get_question_count(self, obj):
        return obj.questions.count()


class LessonSerializer(serializers.ModelSerializer):
    activities = ActivitySerializer(many=True, read_only=True)
    activity_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Lesson
        fields = '__all__'
    
    def get_activity_count(self, obj):
        return obj.activities.count()


class ModuleSerializer(serializers.ModelSerializer):
    lessons = LessonSerializer(many=True, read_only=True)
    lesson_count = serializers.SerializerMethodField()
    progress = serializers.SerializerMethodField()
    
    class Meta:
        model = Module
        fields = '__all__'
    
    def get_lesson_count(self, obj):
        return obj.lessons.count()
    
    def get_progress(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated and request.user.role == 'student':
            try:
                progress = StudentModuleProgress.objects.get(
                    student=request.user,
                    module=obj
                )
                return StudentModuleProgressSerializer(progress).data
            except StudentModuleProgress.DoesNotExist:
                return None
        return None


class StudentModuleProgressSerializer(serializers.ModelSerializer):
    module_title = serializers.CharField(source='module.title', read_only=True)
    student_name = serializers.CharField(source='student.username', read_only=True)
    
    class Meta:
        model = StudentModuleProgress
        fields = '__all__'


class StudentActivityAttemptSerializer(serializers.ModelSerializer):
    activity_title = serializers.CharField(source='activity.title', read_only=True)
    student_name = serializers.CharField(source='student.username', read_only=True)
    
    class Meta:
        model = StudentActivityAttempt
        fields = '__all__'


class BadgeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Badge
        fields = '__all__'


class StudentBadgeSerializer(serializers.ModelSerializer):
    badge = BadgeSerializer(read_only=True)
    student_name = serializers.CharField(source='student.username', read_only=True)
    
    class Meta:
        model = StudentBadge
        fields = '__all__'


class RewardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reward
        fields = '__all__'


class StudentRewardSerializer(serializers.ModelSerializer):
    reward = RewardSerializer(read_only=True)
    
    class Meta:
        model = StudentReward
        fields = '__all__'


class ClassSerializer(serializers.ModelSerializer):
    teacher_name = serializers.CharField(source='teacher.get_full_name', read_only=True)
    student_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Class
        fields = '__all__'
    
    def get_student_count(self, obj):
        return obj.students.count()


class AssignmentSerializer(serializers.ModelSerializer):
    module_title = serializers.CharField(source='module.title', read_only=True)
    teacher_name = serializers.CharField(source='teacher.get_full_name', read_only=True)
    class_name = serializers.CharField(source='class_group.name', read_only=True)
    
    class Meta:
        model = Assignment
        fields = '__all__'


class StudentDashboardSerializer(serializers.Serializer):
    """Serializer for student dashboard data"""
    user = UserSerializer()
    profile = StudentProfileSerializer()
    active_modules = ModuleSerializer(many=True)
    recent_attempts = StudentActivityAttemptSerializer(many=True)
    earned_badges = StudentBadgeSerializer(many=True)
    total_points = serializers.IntegerField()
    modules_completed = serializers.IntegerField()
    current_streak = serializers.IntegerField()
