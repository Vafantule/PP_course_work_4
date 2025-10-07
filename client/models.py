from typing import Any

from django.db import models


class Recipient(models.Model):
    """
    Модель получателя рассылки.
    """
    email: str = models.EmailField(unique=True, verbose_name="Email")
    full_name: str = models.CharField(max_length=255, verbose_name="Ф. И. О.")
    comment: str = models.TextField(blank=True, verbose_name="Комментарий")

    class Meta:
        verbose_name = "Получатель"
        verbose_name_plural = "Получатели"

    def __str__(self):
        """
        Строковое представление получателя.
        """
        return f"{self.full_name} <{self.email}>"


class Message(models.Model):
    """
    Модель сообщения для рассылки.
    """
    subject: str = models.CharField(max_length=255, verbose_name="Тема письма")
    body: str = models.TextField(verbose_name="Тело письма")

    class Meta:
        verbose_name = "Письмо"
        verbose_name_plural = "Письма"

    def __str__(self):
        """
        Строковое представление сообщения.
        """
        return self.subject


class Mailing(models.Model):
    """
    Модель рассылки.
    """
    STATUS_CHOICE = [
        ("created", "Создана"),
        ("launched", "Запущена"),
        ("completed", "Завершена"),
    ]

    start_time: Any = models.DateTimeField(auto_now=True, verbose_name="Дата и время первой отправки")
    end_time: Any = models.DateTimeField(auto_now=True, verbose_name="Дата и время окончания отправки")
    status: str = models.CharField(max_length=16, choices=STATUS_CHOICE, default="created", verbose_name="Статус")
    message: Message = models.ForeignKey(Message, on_delete=models.CASCADE, verbose_name="Сообщение")
    recipients: Any = models.ManyToManyField(Recipient, verbose_name="Получатели")

    class Meta:
        verbose_name = "Рассылка"
        verbose_name_plural = "Рассылки"

    def __str__(self):
        """
        Строковое представление рассылки.
        """
        return f"Рассылка: {self.message.subject} ({self.status})"
