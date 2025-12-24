from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from api import views

router = DefaultRouter()
router.register(r'users', views.UserViewSet, basename='user')
router.register(r'modules', views.ModuleViewSet, basename='module')
router.register(r'lessons', views.LessonViewSet, basename='lesson')
router.register(r'activities', views.ActivityViewSet, basename='activity')
router.register(r'progress', views.StudentProgressViewSet, basename='progress')
router.register(r'badges', views.BadgeViewSet, basename='badge')
router.register(r'student-badges', views.StudentBadgeViewSet, basename='student-badge')
router.register(r'rewards', views.RewardViewSet, basename='reward')
router.register(r'classes', views.ClassViewSet, basename='class')
router.register(r'assignments', views.AssignmentViewSet, basename='assignment')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/auth/register/', views.RegisterViewSet.as_view({'post': 'create'}), name='register'),
    path('api/auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
