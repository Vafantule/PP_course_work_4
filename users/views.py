import logging
from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse_lazy

from users.forms import RegistrationForm


logger = logging.getLogger("client")


def register(request: HttpRequest) -> HttpResponse:
    """
    Регистрация пользователя с подтверждением email.
    """
    if request.method == "POST":
        form = RegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            logger.info(f"Регистрация успешна: пользователь {user.email} (id={user.pk})")
            return redirect("client:index")
        else:
            logger.warning(f"Ошибка регистрации: неверные данные: {form.errors.as_json()}")
    else:
        form = RegistrationForm()
    return render(request, "users/registration.html", {"form": form})


class CustomLoginView(LoginView):
    """
    Вход пользователя на сайт.
    """
    template_name = "users/login.html"
    success_url = reverse_lazy("client:index")
