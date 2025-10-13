from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    """
    Модель пользователя сервиса рассылок.
    """
    email: str = models.EmailField(unique=True, verbose_name="Email")
    avatar: models.ImageField = models.ImageField(upload_to="avatars/", blank=True, null=True, verbose_name="Аватар")
    phone: str = models.CharField(max_length=16, blank=True, verbose_name="Телефон")
    country: str = models.CharField(max_length=50, blank=True, verbose_name="Страна")

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

    def __str__(self):
        return self.email
