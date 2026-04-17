from datetime import timedelta

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.db.models.functions import TruncDate
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import SignUpForm, WorkoutForm
from .models import Workout


def signup_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account is ready. Start logging workouts.")
            return redirect("dashboard")
    else:
        form = SignUpForm()

    return render(request, "signup.html", {"form": form})


@login_required
def dashboard(request):
    workouts = Workout.objects.filter(user=request.user)
    selected_date = request.GET.get("date")
    if selected_date:
        workouts = workouts.filter(date=selected_date)

    total_workouts = workouts.count()
    total_calories = workouts.aggregate(total=Sum("calories"))["total"] or 0
    total_duration = workouts.aggregate(total=Sum("duration"))["total"] or 0
    recent_workouts = workouts[:5]

    today = timezone.localdate()
    chart_start = today - timedelta(days=6)
    chart_rows = (
        Workout.objects.filter(user=request.user, date__gte=chart_start, date__lte=today)
        .annotate(day=TruncDate("date"))
        .values("day")
        .annotate(total=Sum("calories"))
        .order_by("day")
    )
    chart_map = {row["day"]: row["total"] for row in chart_rows}
    chart_labels = []
    chart_values = []
    for offset in range(7):
        day = chart_start + timedelta(days=offset)
        chart_labels.append(day.strftime("%d %b"))
        chart_values.append(chart_map.get(day, 0))

    context = {
        "workouts": workouts,
        "recent_workouts": recent_workouts,
        "total_workouts": total_workouts,
        "total_calories": total_calories,
        "total_duration": total_duration,
        "selected_date": selected_date or "",
        "chart_labels": chart_labels,
        "chart_values": chart_values,
    }
    return render(request, "workouts/dashboard.html", context)


@login_required
def add_workout(request):
    if request.method == "POST":
        form = WorkoutForm(request.POST)
        if form.is_valid():
            workout = form.save(commit=False)
            workout.user = request.user
            workout.save()
            messages.success(request, "Workout added successfully.")
            return redirect("dashboard")
    else:
        form = WorkoutForm(initial={"date": timezone.localdate()})
    return render(request, "workouts/workout_form.html", {"form": form, "page_title": "Add Workout"})


@login_required
def edit_workout(request, pk):
    workout = get_object_or_404(Workout, pk=pk, user=request.user)
    if request.method == "POST":
        form = WorkoutForm(request.POST, instance=workout)
        if form.is_valid():
            form.save()
            messages.success(request, "Workout updated successfully.")
            return redirect("dashboard")
    else:
        form = WorkoutForm(instance=workout)
    return render(request, "workouts/workout_form.html", {"form": form, "page_title": "Edit Workout"})


@login_required
def delete_workout(request, pk):
    workout = get_object_or_404(Workout, pk=pk, user=request.user)
    if request.method == "POST":
        workout.delete()
        messages.success(request, "Workout deleted successfully.")
        return redirect("dashboard")
    return render(request, "workouts/delete_workout.html", {"workout": workout})
