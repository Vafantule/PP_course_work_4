from django import forms
from django.contrib.auth.forms import AuthenticationForm

from .models import CustomUser


class RegistrationForm(forms.ModelForm):
    """
    Форма для создания и редактирования пользователя.
    """
    class Meta:
        model = CustomUser
        fields = ["email", "username", "avatar", "phone", "country", "password1", "password2"]
        widgets = {
            "username": forms.TextInput(attrs={"class:" "form-control"}),
            "password1": forms.PasswordInput(attrs={"class:" "form-control"}),
            "password2": forms.PasswordInput(attrs={"class:" "form-control"})
        }

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if CustomUser.objects.filter(email=email).exists():
            raise forms.ValidationError("Пользователь с таким email уже зарегистрирован.")
        return email


class EmailAuthenticationForm(AuthenticationForm):
    """
    Форма для авторизации по email вместо username.
    """
    username = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={"class": "form-control"}))
