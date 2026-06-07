from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path(
    'create-project/',
    views.create_project,
    name='create_project'
),
path(
    'project/<int:project_id>/',
    views.project_detail,
    name='project_detail'
),

path(
    'project/<int:project_id>/task/',
    views.create_task,
    name='create_task'
),

path(
    'task/<int:task_id>/',
    views.task_detail,
    name='task_detail'
),

path(
    'task/<int:task_id>/comment/',
    views.add_comment,
    name='add_comment'
),
]