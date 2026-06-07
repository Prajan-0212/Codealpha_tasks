from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

from .models import Profile, Project, Task, Comment


def home(request):

    projects = Project.objects.all()

    total_projects = Project.objects.count()

    total_tasks = Task.objects.count()

    completed_tasks = Task.objects.filter(
        status='Completed'
    ).count()

    return render(
        request,
        'home.html',
        {
            'projects': projects,
            'total_projects': total_projects,
            'total_tasks': total_tasks,
            'completed_tasks': completed_tasks
        }
    )


def register(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = User.objects.create_user(
            username=username,
            password=password
        )

        Profile.objects.create(user=user)

        return redirect('login')

    return render(request, 'register.html')


def user_login(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

    return render(request, 'login.html')


def user_logout(request):

    logout(request)

    return redirect('login')


def create_project(request):

    if request.method == 'POST':

        name = request.POST['name']
        description = request.POST['description']

        Project.objects.create(
            name=name,
            description=description,
            created_by=request.user
        )

        return redirect('home')

    return render(request, 'create_project.html')


def project_detail(request, project_id):

    project = Project.objects.get(id=project_id)

    tasks = Task.objects.filter(project=project)

    return render(
        request,
        'project_detail.html',
        {
            'project': project,
            'tasks': tasks
        }
    )

def task_detail(request, task_id):

    task = Task.objects.get(id=task_id)

    comments = Comment.objects.filter(task=task)

    return render(
        request,
        'task_detail.html',
        {
            'task': task,
            'comments': comments
        }
    )

def add_comment(request, task_id):

    task = Task.objects.get(id=task_id)

    if request.method == 'POST':

        text = request.POST['text']

        Comment.objects.create(
            task=task,
            user=request.user,
            text=text
        )

    return redirect(
        'task_detail',
        task_id=task.id
    )


def create_task(request, project_id):

    project = Project.objects.get(id=project_id)

    if request.method == 'POST':

        title = request.POST['title']
        description = request.POST['description']
        status = request.POST['status']
        due_date = request.POST['due_date']

        assigned_user_id = request.POST['assigned_to']

        assigned_user = User.objects.get(
            id=assigned_user_id
        )

        Task.objects.create(
            project=project,
            title=title,
            description=description,
            status=status,
            assigned_to=assigned_user,
            due_date=due_date,
        )

        return redirect(
            'project_detail',
            project_id=project.id
        )

    users = User.objects.all()

    return render(
        request,
        'create_task.html',
        {
            'project': project,
            'users': users
        }
    )


def task_detail(request, task_id):

    task = Task.objects.get(id=task_id)

    comments = Comment.objects.filter(task=task)

    return render(
        request,
        'task_detail.html',
        {
            'task': task,
            'comments': comments
        }
    )


def add_comment(request, task_id):

    task = Task.objects.get(id=task_id)

    if request.method == 'POST':

        text = request.POST['text']

        Comment.objects.create(
            task=task,
            user=request.user,
            text=text
        )

    return redirect(
        'task_detail',
        task_id=task.id
    )