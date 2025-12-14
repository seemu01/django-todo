# tasks/urls.py

from django.urls import path
from . import views
from rest_framework import routers
from .api import views as api_views
from .views import welcome,index

app_name = 'tasks'

urlpatterns = [
    path('', views.index, name='index'),
    path('create/', views.create_todo, name='create'),
    path('<int:pk>/', views.detail, name='detail'),
    path('<int:pk>/edit/', views.edit_todo, name='edit'),
    path('<int:pk>/delete/', views.delete_todo, name='delete'),
    path('signup/',views.signup,name='signup'),
    path("welcome/", welcome, name="welcome"),
]

# DRF router for API endpoints
router = routers.DefaultRouter()
router.register(r'api/todos', api_views.TodoViewSet, basename='api-todos')

# append API URLs
urlpatterns += router.urls
