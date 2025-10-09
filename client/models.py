from typing import Any

from django.db import models
from django.utils import timezone

from users.models import CustomUser


class Recipient(models.Model):
    """
    Модель получателя рассылки.
    """
    email: str = models.EmailField(unique=True, verbose_name="Email")
    full_name: str = models.CharField(max_length=255, verbose_name="Ф. И. О.")
    comment: str = models.TextField(blank=True, verbose_name="Комментарий")
    owner = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="recipients", verbose_name="Владелец",
                              null=True)

    class Meta:
        verbose_name = "Получатель"
        verbose_name_plural = "Получатели"
        permissions = [
            ("view_all_recipients", "Может просматривать всех получателей")
        ]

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
    owner = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="messages", verbose_name="Владелец",
                              null=True)

    class Meta:
        verbose_name = "Письмо"
        verbose_name_plural = "Письма"
        permissions = [
            ("view_all_messages", "Может просматривать все сообщения")
        ]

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

    start_time: Any = models.DateTimeField(verbose_name="Дата и время первой отправки")
    end_time: Any = models.DateTimeField(verbose_name="Дата и время окончания отправки")
    status: str = models.CharField(max_length=16, choices=STATUS_CHOICE, default="created", verbose_name="Статус")
    message: Message = models.ForeignKey(Message, on_delete=models.CASCADE, verbose_name="Сообщение")
    recipients: Any = models.ManyToManyField(Recipient, verbose_name="Получатель")
    owner = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="mailings", verbose_name="Владелец",
                              null=True)

    class Meta:
        verbose_name = "Рассылка"
        verbose_name_plural = "Рассылки"
        permissions = [
            ("view_all_mailings", "Может просматривать все рассылки"),
            ("disable_mailings", "Может отключать рассылки")
        ]

    def __str__(self):
        """
        Строковое представление рассылки.
        """
        return f"Рассылка: {self.message.subject} ({self.status})"


class Attempt(models.Model):
    """
    Модель попытки рассылки.
    """
    STATUS_CHOICE = [
        ("success", "Успех"),
        ("error", "Ошибка"),
    ]
    mailing: Mailing = models.ForeignKey(Mailing, on_delete=models.CASCADE, verbose_name="Рассылка")
    recipient: Recipient = models.ForeignKey(Recipient, on_delete=models.CASCADE, verbose_name="Получатель")
    status: str = models.CharField(max_length=8, choices=STATUS_CHOICE, verbose_name="Статус попытки")
    timestamp: Any = models.DateTimeField(default=timezone.now, verbose_name="Дата и время попытки")
    server_response: str = models.TextField(blank=True, verbose_name="Ответ сервера")

    class Meta:
        verbose_name = "Попытка рассылки"
        verbose_name_plural = "Попытки рассылок"

    def __str__(self):
        """
        Строковое представление рассылки.
        """
        return f"Попытка: {self.mailing} для {self.recipient} [{self.status}]"
