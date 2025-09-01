from django.urls import path, include
from rest_framework.routers import DefaultRouter
from tasks import views

router = DefaultRouter()
router.register(r'tasks', views.TaskViewSet, basename='task')

app_name = 'tasks'

urlpatterns = [
    # HTML views
    path('', views.dashboard, name='dashboard'),
    path('create/', views.task_create, name='task_create'),
    path('<int:pk>/edit/', views.task_update, name='task_update'),
    path('<int:pk>/delete/', views.task_delete, name='task_delete'),

    # API endpoints
    path('', include(router.urls)),
]
