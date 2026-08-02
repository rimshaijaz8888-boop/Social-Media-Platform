from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('profile/<str:username>/', views.user_profile, name='user_profile'),  
    path('follow/<str:username>/', views.follow_user, name='follow_user'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('search/', views.search_users, name='search_users'),
    path(
    "followers/<str:username>/",
    views.followers_list,
    name="followers_list"
),

path(
    "following/<str:username>/",
    views.following_list,
    name="following_list"
),
]

