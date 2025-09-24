from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("signup/", views.signup_view, name="signup"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    path("play/<int:topic_id>/", views.play_quiz, name="play_quiz"),
    path("submit/<int:topic_id>/", views.submit_quiz, name="submit_quiz"),
    path("result/<int:topic_id>/", views.result, name="result"),

    path("dashboard/", views.dashboard, name="dashboard"),
]
