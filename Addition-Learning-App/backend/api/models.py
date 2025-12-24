from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
import uuid

class User(AbstractUser):
    """Extended user model supporting multiple roles"""
    ROLE_CHOICES = [
        ('student', 'Student'),
        ('teacher', 'Teacher'),
        ('parent', 'Parent'),
        ('admin', 'Administrator'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    avatar_color = models.CharField(max_length=7, default='#4F46E5')  # Hex color
    date_of_birth = models.DateField(null=True, blank=True)
    grade_level = models.CharField(max_length=20, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'users'
        
    def __str__(self):
        return f"{self.username} ({self.role})"


class StudentProfile(models.Model):
    """Extended profile for students"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    parent = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='children')
    teacher = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='students')
    mascot_customization = models.JSONField(default=dict)  # Store customization options
    preferred_language = models.CharField(max_length=10, default='en')
    audio_enabled = models.BooleanField(default=True)
    difficulty_level = models.CharField(max_length=20, default='medium')  # low, medium, high
    total_points = models.IntegerField(default=0)
    current_streak = models.IntegerField(default=0)
    longest_streak = models.IntegerField(default=0)
    last_activity_date = models.DateField(null=True, blank=True)
    
    class Meta:
        db_table = 'student_profiles'
    
    def __str__(self):
        return f"Profile: {self.user.username}"


class Module(models.Model):
    """Learning modules (e.g., Number Foundations, Introduction to Addition)"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    number = models.IntegerField(unique=True)  # Module 1, 2, 3, etc.
    title = models.CharField(max_length=200)
    description = models.TextField()
    grade_level = models.CharField(max_length=50)  # K, 1, K-1
    order_index = models.IntegerField()
    is_active = models.BooleanField(default=True)
    icon = models.CharField(max_length=50, default='📚')  # Emoji or icon name
    color = models.CharField(max_length=7, default='#4F46E5')
    estimated_duration_minutes = models.IntegerField(default=30)
    prerequisites = models.ManyToManyField('self', blank=True, symmetrical=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'modules'
        ordering = ['order_index']
    
    def __str__(self):
        return f"Module {self.number}: {self.title}"


class Lesson(models.Model):
    """Individual lessons within modules"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200)
    description = models.TextField()
    order_index = models.IntegerField()
    lesson_type = models.CharField(max_length=50)  # tutorial, practice, assessment, game
    content = models.JSONField(default=dict)  # Flexible content structure
    is_active = models.BooleanField(default=True)
    estimated_duration_minutes = models.IntegerField(default=10)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'lessons'
        ordering = ['module', 'order_index']
        unique_together = ['module', 'order_index']
    
    def __str__(self):
        return f"{self.module.title} - {self.title}"


class Activity(models.Model):
    """Individual activities within lessons"""
    ACTIVITY_TYPES = [
        ('counting', 'Counting Exercise'),
        ('number_recognition', 'Number Recognition'),
        ('manipulatives', 'Virtual Manipulatives'),
        ('ten_frame', 'Ten Frame Activity'),
        ('number_line', 'Number Line Activity'),
        ('equation_builder', 'Equation Builder'),
        ('word_problem', 'Word Problem'),
        ('quiz', 'Quiz'),
        ('game', 'Educational Game'),
        ('assessment', 'Assessment'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='activities')
    title = models.CharField(max_length=200)
    activity_type = models.CharField(max_length=50, choices=ACTIVITY_TYPES)
    instructions = models.TextField()
    order_index = models.IntegerField()
    difficulty = models.CharField(max_length=20, default='medium')  # easy, medium, hard
    points_possible = models.IntegerField(default=10)
    mastery_threshold = models.FloatField(default=0.8)  # 80% accuracy required
    config = models.JSONField(default=dict)  # Activity-specific configuration
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'activities'
        ordering = ['lesson', 'order_index']
    
    def __str__(self):
        return f"{self.lesson.title} - {self.title}"


class Question(models.Model):
    """Questions for activities"""
    QUESTION_TYPES = [
        ('multiple_choice', 'Multiple Choice'),
        ('fill_blank', 'Fill in the Blank'),
        ('drag_drop', 'Drag and Drop'),
        ('number_input', 'Number Input'),
        ('true_false', 'True/False'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    activity = models.ForeignKey(Activity, on_delete=models.CASCADE, related_name='questions')
    question_text = models.TextField()
    question_type = models.CharField(max_length=50, choices=QUESTION_TYPES)
    correct_answer = models.JSONField()  # Flexible answer format
    choices = models.JSONField(null=True, blank=True)  # For multiple choice
    explanation = models.TextField(blank=True)
    hint = models.TextField(blank=True)
    visual_aids = models.JSONField(default=dict)  # Images, manipulatives to show
    order_index = models.IntegerField()
    difficulty_level = models.CharField(max_length=20, default='medium')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'questions'
        ordering = ['activity', 'order_index']
    
    def __str__(self):
        return f"Q: {self.question_text[:50]}"


class StudentModuleProgress(models.Model):
    """Track student progress through modules"""
    STATUS_CHOICES = [
        ('not_started', 'Not Started'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('mastered', 'Mastered'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='module_progress')
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name='student_progress')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='not_started')
    progress_percentage = models.FloatField(default=0.0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    time_spent_seconds = models.IntegerField(default=0)
    attempts = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'student_module_progress'
        unique_together = ['student', 'module']
    
    def __str__(self):
        return f"{self.student.username} - {self.module.title} ({self.status})"


class StudentActivityAttempt(models.Model):
    """Track individual activity attempts"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activity_attempts')
    activity = models.ForeignKey(Activity, on_delete=models.CASCADE, related_name='attempts')
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    time_spent_seconds = models.IntegerField(default=0)
    score = models.FloatField(null=True, blank=True, validators=[MinValueValidator(0), MaxValueValidator(100)])
    points_earned = models.IntegerField(default=0)
    is_completed = models.BooleanField(default=False)
    responses = models.JSONField(default=list)  # Store all question responses
    strategies_used = models.JSONField(default=list)  # Track which strategies student used
    
    class Meta:
        db_table = 'student_activity_attempts'
        ordering = ['-started_at']
    
    def __str__(self):
        return f"{self.student.username} - {self.activity.title} - {self.started_at}"


class Badge(models.Model):
    """Achievement badges"""
    BADGE_TYPES = [
        ('completion', 'Completion'),
        ('mastery', 'Mastery'),
        ('streak', 'Streak'),
        ('speed', 'Speed'),
        ('accuracy', 'Accuracy'),
        ('special', 'Special Achievement'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    description = models.TextField()
    badge_type = models.CharField(max_length=50, choices=BADGE_TYPES)
    icon = models.CharField(max_length=100)  # Emoji or icon identifier
    color = models.CharField(max_length=7, default='#FFD700')
    criteria = models.JSONField()  # Conditions to earn badge
    points_value = models.IntegerField(default=50)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'badges'
    
    def __str__(self):
        return self.name


class StudentBadge(models.Model):
    """Badges earned by students"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='earned_badges')
    badge = models.ForeignKey(Badge, on_delete=models.CASCADE, related_name='earned_by')
    earned_at = models.DateTimeField(auto_now_add=True)
    context = models.JSONField(default=dict)  # Additional context about how it was earned
    
    class Meta:
        db_table = 'student_badges'
        unique_together = ['student', 'badge']
        ordering = ['-earned_at']
    
    def __str__(self):
        return f"{self.student.username} earned {self.badge.name}"


class Reward(models.Model):
    """Virtual rewards students can collect"""
    REWARD_TYPES = [
        ('sticker', 'Sticker'),
        ('avatar_item', 'Avatar Customization'),
        ('background', 'Background Theme'),
        ('manipulative_skin', 'Manipulative Skin'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    description = models.TextField()
    reward_type = models.CharField(max_length=50, choices=REWARD_TYPES)
    image_url = models.CharField(max_length=500)
    cost_points = models.IntegerField(default=0)  # 0 means earned through achievement
    unlock_criteria = models.JSONField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'rewards'
    
    def __str__(self):
        return self.name


class StudentReward(models.Model):
    """Rewards collected by students"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='rewards')
    reward = models.ForeignKey(Reward, on_delete=models.CASCADE)
    earned_at = models.DateTimeField(auto_now_add=True)
    is_equipped = models.BooleanField(default=False)  # For avatar items
    
    class Meta:
        db_table = 'student_rewards'
        unique_together = ['student', 'reward']
    
    def __str__(self):
        return f"{self.student.username} - {self.reward.name}"


class Class(models.Model):
    """Teacher's class/group"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=200)
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='classes')
    grade_level = models.CharField(max_length=50)
    school_year = models.CharField(max_length=20)
    students = models.ManyToManyField(User, related_name='enrolled_classes', blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'classes'
        verbose_name_plural = 'Classes'
    
    def __str__(self):
        return f"{self.name} - {self.teacher.username}"


class Assignment(models.Model):
    """Teacher assignments for specific modules/activities"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='assignments')
    class_group = models.ForeignKey(Class, on_delete=models.CASCADE, related_name='assignments')
    title = models.CharField(max_length=200)
    description = models.TextField()
    module = models.ForeignKey(Module, on_delete=models.CASCADE, null=True, blank=True)
    activities = models.ManyToManyField(Activity, blank=True)
    assigned_date = models.DateTimeField(auto_now_add=True)
    due_date = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'assignments'
        ordering = ['-assigned_date']
    
    def __str__(self):
        return f"{self.title} - {self.class_group.name}"
