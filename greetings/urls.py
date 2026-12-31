from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns = [
    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("", views.home, name="home"),
    path("create/", views.create_greeting, name="create_greeting"),
    path("g/<slug:slug>/", views.greeting_detail, name="greeting_detail"),
    path("view/<slug:slug>/", views.public_greeting, name="public_greeting"),
    path("view/<slug:slug>/memory/<int:memory_id>/", views.protected_memory_file, name="protected_memory_file"),
    path("view/<slug:slug>/music/", views.protected_music_file, name="protected_music_file"),
]
