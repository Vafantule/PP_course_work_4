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
        Строковое представление получателя.
        """
        return self.subject
