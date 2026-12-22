from django.urls import path, include
from . import views
from django.contrib.auth.views import LoginView, LogoutView
from rest_framework.routers import DefaultRouter
from .views import ExerciseViewSet


router = DefaultRouter()
router.register('exercises', ExerciseViewSet)

urlpatterns = [
    path("exercises/", views.exercises, name="exercises"),
    path("exercises-class/", views.ExerciseListView.as_view(), name="exercises_class"),
    path('exercises/<int:pk>/', views.exercise_detail, name='exercise_detail'),
    path('', views.exercises),
    path('exercises/create/', views.exercise_create, name='exercise_create'),
    path('register/', views.register, name='register'),
    
    path('login/', LoginView.as_view(
    template_name='fitness/login.html'), name='login'),
    
    path('logout/', LogoutView.as_view(), name='logout'),

    path('api/', include(router.urls)),
]
