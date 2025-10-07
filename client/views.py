from django.views.generic import ListView

from .models import Recipient


class RecipientListView(ListView):
    """
    Контроллер для просмотра списка получателей рассылки.
    """
    model = Recipient
    template_name = "client/recipient_list.html"
    context_object_name = "recipients"
