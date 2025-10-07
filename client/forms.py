from django import forms

from .models import Recipient


class RecipientForm(forms.ModelForm):
    """
    Форма для создания и редактирования получателя рассылки.
    """
    class Meta:
        model = Recipient
        fields = ["email", "full_name", "comment"]
