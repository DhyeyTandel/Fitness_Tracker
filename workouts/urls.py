from django.contrib.auth import views as auth_views
from django.urls import path

from .views import add_workout, dashboard, delete_workout, edit_workout, signup_view


urlpatterns = [
    path("", dashboard, name="dashboard"),
    path("add/", add_workout, name="add_workout"),
    path("edit/<int:pk>/", edit_workout, name="edit_workout"),
    path("delete/<int:pk>/", delete_workout, name="delete_workout"),
    path("signup/", signup_view, name="signup"),
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="login.html"),
        name="login",
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]
