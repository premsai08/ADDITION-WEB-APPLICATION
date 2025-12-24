from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import (
    User, StudentProfile, Module, Lesson, Activity, Question,
    StudentModuleProgress, StudentActivityAttempt, Badge,
    StudentBadge, Reward, StudentReward, Class, Assignment
)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'role', 'first_name', 'last_name', 'is_active']
    list_filter = ['role', 'is_active', 'is_staff']
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('role', 'avatar_color', 'date_of_birth', 'grade_level')}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Additional Info', {'fields': ('role', 'avatar_color', 'date_of_birth', 'grade_level')}),
    )


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'parent', 'teacher', 'total_points', 'current_streak']
    list_filter = ['difficulty_level', 'audio_enabled']
    search_fields = ['user__username', 'user__email']


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ['number', 'title', 'grade_level', 'order_index', 'is_active']
    list_filter = ['grade_level', 'is_active']
    search_fields = ['title', 'description']
    ordering = ['order_index']


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'module', 'order_index', 'lesson_type', 'is_active']
    list_filter = ['module', 'lesson_type', 'is_active']
    search_fields = ['title', 'description']
    ordering = ['module', 'order_index']


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ['title', 'lesson', 'activity_type', 'difficulty', 'points_possible', 'is_active']
    list_filter = ['activity_type', 'difficulty', 'is_active']
    search_fields = ['title', 'instructions']
    ordering = ['lesson', 'order_index']


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['question_text', 'activity', 'question_type', 'difficulty_level', 'order_index']
    list_filter = ['question_type', 'difficulty_level']
    search_fields = ['question_text']
    ordering = ['activity', 'order_index']


@admin.register(StudentModuleProgress)
class StudentModuleProgressAdmin(admin.ModelAdmin):
    list_display = ['student', 'module', 'status', 'progress_percentage', 'started_at', 'completed_at']
    list_filter = ['status', 'module']
    search_fields = ['student__username', 'module__title']
    date_hierarchy = 'started_at'


@admin.register(StudentActivityAttempt)
class StudentActivityAttemptAdmin(admin.ModelAdmin):
    list_display = ['student', 'activity', 'score', 'points_earned', 'is_completed', 'started_at']
    list_filter = ['is_completed', 'activity__activity_type']
    search_fields = ['student__username', 'activity__title']
    date_hierarchy = 'started_at'


@admin.register(Badge)
class BadgeAdmin(admin.ModelAdmin):
    list_display = ['name', 'badge_type', 'points_value', 'is_active']
    list_filter = ['badge_type', 'is_active']
    search_fields = ['name', 'description']


@admin.register(StudentBadge)
class StudentBadgeAdmin(admin.ModelAdmin):
    list_display = ['student', 'badge', 'earned_at']
    list_filter = ['badge', 'earned_at']
    search_fields = ['student__username', 'badge__name']
    date_hierarchy = 'earned_at'


@admin.register(Reward)
class RewardAdmin(admin.ModelAdmin):
    list_display = ['name', 'reward_type', 'cost_points', 'is_active']
    list_filter = ['reward_type', 'is_active']
    search_fields = ['name', 'description']


@admin.register(StudentReward)
class StudentRewardAdmin(admin.ModelAdmin):
    list_display = ['student', 'reward', 'earned_at', 'is_equipped']
    list_filter = ['is_equipped', 'reward__reward_type']
    search_fields = ['student__username', 'reward__name']
    date_hierarchy = 'earned_at'


@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ['name', 'teacher', 'grade_level', 'school_year', 'is_active']
    list_filter = ['grade_level', 'school_year', 'is_active']
    search_fields = ['name', 'teacher__username']


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ['title', 'teacher', 'class_group', 'module', 'assigned_date', 'due_date']
    list_filter = ['assigned_date', 'due_date', 'is_active']
    search_fields = ['title', 'description', 'teacher__username']
    date_hierarchy = 'assigned_date'
