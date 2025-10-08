from django import forms

from .models import CustomUser


class RecipientForm(forms.ModelForm):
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
