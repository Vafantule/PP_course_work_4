from django import forms

from .models import Message, Recipient


class RecipientForm(forms.ModelForm):
    """
    Форма для создания и редактирования получателя рассылки.
    """
    class Meta:
        model = Recipient
        fields = ["email", "full_name", "comment"]


class MessageForm(forms.ModelForm):
    """
    Форма для создания и редактирования сообщения.
    """
    class Meta:
        model = Message
        fields = ["subject", "body"]
