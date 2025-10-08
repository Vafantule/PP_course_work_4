from typing import Any

from django import forms

from .models import Mailing, Message, Recipient


class RecipientForm(forms.ModelForm):
    """
    Форма для создания и редактирования получателя рассылки с Bootstrap-стилями.
    """
    class Meta:
        model = Recipient
        fields = ["email", "full_name", "comment"]
        widgets = {
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "full_name": forms.TextInput(attrs={"class": "form-control"}),
            "comment": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }


class MessageForm(forms.ModelForm):
    """
    Форма для создания и редактирования сообщения.
    """
    class Meta:
        model = Message
        fields = ["subject", "body"]


class MailingForm(forms.ModelForm):
    """
    Форма для создания и редактирования рассылки.
    """
    class Meta:
        model = Mailing
        fields = ["start_time", "end_time", "status", "message", "recipients"]
        widgets ={
            "recipients": forms.CheckboxSelectMultiple,
        }
