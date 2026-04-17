from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Workout


class DateInput(forms.DateInput):
    input_type = "date"


class StyledFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            css_class = "form-control"
            if isinstance(field.widget, forms.CheckboxInput):
                css_class = "form-check-input"
            field.widget.attrs.setdefault("class", css_class)


class SignUpForm(StyledFormMixin, UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")


class WorkoutForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Workout
        fields = ("exercise", "duration", "calories", "date")
        widgets = {
            "date": DateInput(),
        }
