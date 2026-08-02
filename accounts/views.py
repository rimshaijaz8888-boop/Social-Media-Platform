

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from posts.models import Post
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from posts.models import Post, Comment, Notification 
from .models import Profile


def register(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = User.objects.create_user(
            username=username,
            password=password
        )
        user.save()

        return redirect('login')

    return render(request, 'register.html')


def user_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect('home')

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('login')

@login_required
def follow_user(request, username):

    user_to_follow = get_object_or_404(User, username=username)

    profile = Profile.objects.get_or_create(user=request.user)[0]

    if request.user != user_to_follow:

        if user_to_follow in profile.followers.all():
            profile.followers.remove(user_to_follow)

        else:
            profile.followers.add(user_to_follow)

            Notification.objects.create(
                user=user_to_follow,
                sender=request.user,
                message=f"{request.user.username} started following you"
            )

    return redirect("profile")

@login_required
def profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    posts = Post.objects.filter(user=request.user)

    return render(request, "profile.html", {
        "profile": profile,
        "posts": posts
    })
    
@login_required
def user_profile(request, username):
    user = get_object_or_404(User, username=username)

    profile, created = Profile.objects.get_or_create(user=user)

    posts = Post.objects.filter(user=user)

    return render(request, "user_profile.html", {
        "profile": profile,
        "posts": posts,
        "user_profile": user
    })
@login_required
def edit_profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        profile.bio = request.POST.get("bio")
        profile.save()

        return redirect("profile")

    return render(request, "edit_profile.html", {
        "profile": profile
    })

@login_required
def search_users(request):
    query = request.GET.get("q")

    users = []

    if query:
        users = User.objects.filter(
            Q(username__icontains=query)
        )

    return render(request, "search_users.html", {
        "users": users,
        "query": query
    })
@login_required
def followers_list(request, username):
    user = get_object_or_404(User, username=username)

    profile, created = Profile.objects.get_or_create(user=user)

    followers = profile.followers.all()

    return render(request, "followers.html", {
        "user": user,
        "followers": followers
    })


@login_required
def following_list(request, username):
    user = get_object_or_404(User, username=username)

    following = user.following.all()

    return render(request, "following.html", {
        "user": user,
        "following": following
    })