from django.contrib.auth import login
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect

from users.forms import RegistrationForm


def register(request: HttpRequest) -> HttpResponse:
    """
    Регистрация пользователя с подтверждением email.
    """
    if request.method == "POST":
        form = RegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("client:index")
    else:
        form = RegistrationForm()
    return render(request, "sers/registration.html", {"form": form})
