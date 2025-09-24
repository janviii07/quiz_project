from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.db.models import Sum
from .models import Topic, Question, Choice, Result


# Homepage – shows all topics
def home(request):
    topics = Topic.objects.all()
    return render(request, "quizio/home.html", {"topics": topics})


# Sign up
def signup_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # auto login after signup
            return redirect("home")
        else:
            messages.error(request, "Something went wrong. Try again.")
    else:
        form = UserCreationForm()
    return render(request, "quizio/signup.html", {"form": form})


# Login
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, "quizio/login.html", {"form": form})


# Logout
def logout_view(request):
    logout(request)
    return redirect("home")


# Play quiz
@login_required(login_url="login")
def play_quiz(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)
    questions = Question.objects.filter(topic=topic)
    return render(request, "quizio/play_quiz.html", {"topic": topic, "questions": questions})


# Submit quiz
@login_required(login_url="login")
def submit_quiz(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)
    questions = Question.objects.filter(topic=topic)

    score = 0
    total = questions.count()

    for question in questions:
        selected = request.POST.get(str(question.id))
        if selected:
            choice = Choice.objects.get(id=int(selected))
            if choice.is_correct:
                score += 1

    # Save result
    Result.objects.create(user=request.user, topic=topic, score=score, total=total)

    return redirect("result", topic_id=topic.id)


# Show result
@login_required(login_url="login")
def result(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)
    result = Result.objects.filter(user=request.user, topic=topic).last()
    return render(request, "quizio/result.html", {"topic": topic, "result": result})


# Dashboard
@login_required(login_url="login")
def dashboard(request):
    # Get user results
    results = Result.objects.filter(user=request.user)

    total_quizzes = results.count()
    total_score = results.aggregate(Sum("score"))["score__sum"] or 0

    # Leaderboard: Top 3 users by total score
    leaderboard = (
        Result.objects.values("user__username")
        .annotate(total=Sum("score"))
        .order_by("-total")[:3]
    )

    return render(request, "quizio/dashboard.html", {
        "total_quizzes": total_quizzes,
        "total_score": total_score,
        "leaderboard": leaderboard
    })
