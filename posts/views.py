from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .models import Post, Comment, Notification
from accounts.models import Profile


@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.user in post.likes.all():
        post.likes.remove(request.user)

    else:
        post.likes.add(request.user)

        if post.user != request.user:
            Notification.objects.create(
                user=post.user,
                sender=request.user,
                message=f"{request.user.username} liked your post"
            )

    return redirect("home")


@login_required
def notifications(request):
    notifications = request.user.notifications.all().order_by("-created_at")

    return render(request, "notifications.html", {
        "notifications": notifications
    })


@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if post.user == request.user:
        post.delete()

    return redirect("home")


@login_required
def home(request):

    if request.method == "POST":

        if "content" in request.POST:
            Post.objects.create(
                user=request.user,
                content=request.POST["content"],
                image=request.FILES.get("image")
            )

        elif "comment" in request.POST:
            post = Post.objects.get(id=request.POST["post_id"])

            Comment.objects.create(
                post=post,
                user=request.user,
                text=request.POST["comment"]
            )
        if post.user != request.user:
         Notification.objects.create(
        user=post.user,
        sender=request.user,
        message=f"{request.user.username} commented on your post"
    ) 
            

        return redirect("home")

    profile, created = Profile.objects.get_or_create(user=request.user)

    following_users = profile.followers.all()

    posts = Post.objects.filter(
        user__in=list(following_users) + [request.user]
    ).order_by("-created_at")

    return render(request, "home.html", {
        "posts": posts
    })

@login_required
def follow_user(request, username):

    user_to_follow = get_object_or_404(User, username=username)

    profile = Profile.objects.get(user=request.user)


    if request.user != user_to_follow:

        if profile.followers.filter(id=user_to_follow.id).exists():

            profile.followers.remove(user_to_follow)

        else:

            profile.followers.add(user_to_follow)

            Notification.objects.create(
                user=user_to_follow,
                sender=request.user,
                message=f"{request.user.username} started following you"
            )
            print("FOLLOW NOTIFICATION CREATED")


    return redirect("profile")


@login_required
def post_detail(request, post_id):

    post = get_object_or_404(Post, id=post_id)

    return render(request, "post_detail.html", {
        "post": post
    })


@login_required
def edit_post(request, post_id):

    post = get_object_or_404(Post, id=post_id)


    if post.user != request.user:
        return redirect("home")


    if request.method == "POST":

        post.content = request.POST["content"]
        post.save()

        return redirect("home")


    return render(request, "edit_post.html", {
        "post": post
    })