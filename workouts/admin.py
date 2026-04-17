from django.contrib import admin

from .models import Workout


@admin.register(Workout)
class WorkoutAdmin(admin.ModelAdmin):
    list_display = ("exercise", "user", "duration", "calories", "date")
    list_filter = ("date", "exercise")
    search_fields = ("exercise", "user__username")
