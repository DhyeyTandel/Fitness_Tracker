from datetime import date

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Workout


class WorkoutViewsTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="tester", password="StrongPass123")

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_signup_creates_user_and_redirects(self):
        response = self.client.post(
            reverse("signup"),
            {
                "username": "newuser",
                "email": "new@example.com",
                "password1": "StrongPass123",
                "password2": "StrongPass123",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username="newuser").exists())

    def test_logged_in_user_can_create_workout(self):
        self.client.login(username="tester", password="StrongPass123")
        response = self.client.post(
            reverse("add_workout"),
            {
                "exercise": "Push-ups",
                "duration": 20,
                "calories": 120,
                "date": date.today(),
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Workout.objects.filter(user=self.user).count(), 1)
