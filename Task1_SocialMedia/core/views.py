from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Profile, Post, Comment


def home(request):

    if request.method == 'POST':

        content = request.POST['content']

        Post.objects.create(
            user=request.user,
            content=content
        )

    posts = Post.objects.all().order_by('-created_at')

    return render(request, 'home.html', {'posts': posts})


def register(request):

    if request.method == 'POST':

        username = request.POST['username']

        email = request.POST['email']

        password = request.POST['password']

        user = User.objects.create_user(
            username=username,
            email=email,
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

def add_comment(request, post_id):

    if request.method == 'POST':

        post = Post.objects.get(id=post_id)

        content = request.POST['content']

        Comment.objects.create(
            user=request.user,
            post=post,
            content=content
        )

    return redirect('home')

def like_post(request, post_id):

    post = Post.objects.get(id=post_id)

    if request.user in post.likes.all():

        post.likes.remove(request.user)

    else:

        post.likes.add(request.user)

    return redirect('home')

def follow_user(request, user_id):

    user_to_follow = User.objects.get(id=user_id)

    profile = Profile.objects.get(user=user_to_follow)

    if request.user in profile.followers.all():

        profile.followers.remove(request.user)

    else:

        profile.followers.add(request.user)

    return redirect('home')