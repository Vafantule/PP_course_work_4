import logging

from django.core.cache import cache
from django.http import HttpRequest, HttpResponse, HttpResponseNotFound, HttpResponseServerError
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_control
from django.views.generic import DetailView, ListView
from django.views.generic.edit import DeleteView
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin

from .forms import MailingForm, MessageForm, RecipientForm
from .models import Attempt, Mailing, Message, Recipient
from .services import send_mailing


logger = logging.getLogger('client')


def index(request: HttpRequest) -> HttpResponse:
    """
    Главная страница с выводом статистики и краткой информацией.
    """
    context = {
        "recipient_count": Recipient.objects.count(),
        "message_count": Message.objects.count(),
        "mailing_count": Mailing.objects.count(),
        "attempt_count": Attempt.objects.count(),
        "recipients": Recipient.objects.all()[:5],
        "messages": Message.objects.all()[:5],
        "mailings": Mailing.objects.all()[:5],
        "attempts": Attempt.objects.all()[:5],
    }
    return render(request, "client/index.html", context)


# Блок получателей рассылки
@method_decorator(cache_control(public=True, max_age=3600), name='dispatch')
class RecipientListView(LoginRequiredMixin, ListView):
    """
    Контроллер для просмотра списка получателей рассылки.
    """
    model = Recipient
    template_name = "client/recipients_list.html"
    context_object_name = "recipients"

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="Менеджеры").exists():
            return Recipient.objects.all()
        return Recipient.objects.filter(owner=user)


class RecipientCreateView(View):
    """
    Контроллер для добавления нового получателя рассылки.
    """
    def get(self, request: HttpRequest) -> HttpResponse:
        form = RecipientForm()
        return render(request, "client/recipient_form.html", {"form": form})

    def post(self, request: HttpRequest) -> HttpResponse:
        form = RecipientForm(request.POST)
        if form.is_valid():
            recipient = form.save(commit=False)
            recipient.owner = request.user
            recipient.save()
            logger.info(f"Создан получатель #{recipient.pk} пользователем {request.user.email}")
            return redirect("client:recipients_list")
        return render(request, "client/recipient_form.html", {"form": form})


class RecipientUpdateView(View):
    """
    Контроллер для редактирования получателя рассылки.
    """
    def get(self, request: HttpRequest, pk: int) -> HttpResponse:
        recipient = get_object_or_404(Recipient, pk=pk)
        form = RecipientForm(instance=recipient)
        return render(request, "client/recipient_form.html", {'form': form})

    def post(self, request: HttpRequest, pk: int) -> HttpResponse:
        recipient = get_object_or_404(Recipient, pk=pk)
        form = RecipientForm(request.POST, instance=recipient)
        if form.is_valid():
            form.save()
            logger.info(f"Рассылка #{recipient.pk} изменена пользователем {request.user.email}")
            return redirect("client:recipients_list")
        return render(request, "client/recipient_form.html", {"form": form})


class RecipientDeleteView(View):
    """
    Контроллер для удаления получателя рассылки.
    """
    def get(self, request: HttpRequest, pk: int) -> HttpResponse:
        recipient = get_object_or_404(Recipient, pk=pk)
        return render(request, "client/recipient_confirm_delete.html", {"recipient": recipient})

    def post(self, request: HttpRequest, pk: int) -> HttpResponse:
        try:
            recipient = get_object_or_404(Recipient, pk=pk)
            recipient.delete()
            logger.info(f"Получатель #{pk} удален пользователем {request.user.email}")
            return redirect("client:recipients_list")
        except Recipient.DoesNotExist:
            logger.warning(f"Попытка удалить несуществующего получателя #{pk} пользователем {request.user.email}")
            return HttpResponseNotFound("Recipient not found")
        except Exception as exc:
            logger.error(f"Ошибка при удалении получателя #{pk}: {exc}")
            return HttpResponseServerError("Ошибка сервера")


# Блок сообщений
@method_decorator(cache_control(public=True, max_age=3600), name='dispatch')
class MessageListView(LoginRequiredMixin, ListView):
    """
    Контроллер для просмотра списка сообщений.
    """
    model = Message
    template_name = "client/messages_list.html"
    context_object_name = "messages"

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="Менеджеры").exists():
            return Message.objects.all()
        return Message.objects.filter(owner=user)


class MessageCreateView(View):
    """
    Контроллер для добавления нового сообщения.
    """
    def get(self, request: HttpRequest) -> HttpResponse:
        form = MessageForm()
        return render(request, "client/message_form.html", {"form": form})

    def post(self, request: HttpRequest) -> HttpResponse:
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.owner = request.user
            message.save()
            logger.info(f"Создано сообщение #{message.pk} пользователем {request.user.email}")
            return redirect("client:messages_list")
        return render(request, "client/message_form.html", {"form": form})


class MessageUpdateView(View):
    """
    Контроллер для редактирования сообщения.
    """
    def get(self, request: HttpRequest, pk: int) -> HttpResponse:
        message = get_object_or_404(Message, pk=pk)
        form = MessageForm(instance=message)
        return render(request, "client/message_form.html", {"form": form})

    def post(self, request: HttpRequest, pk: int) -> HttpResponse:
        message = get_object_or_404(Message, pk=pk)
        form = MessageForm(request.POST, instance=message)
        if form.is_valid():
            form.save()
            logger.info(f"Сообщение #{message.pk} изменено пользователем {request.user.email}")
            return redirect("client:messages_list")
        return render(request, "client/message_form.html", {"form": form})


class MessageDeleteView(View):
    """
    Контроллер для удаления сообщения.
    """
    def get(self, request: HttpRequest, pk: int) -> HttpResponse:
        message = get_object_or_404(Message, pk=pk)
        return render(request, "client/message_confirm_delete.html", {"message": message})

    def post(self, request: HttpRequest, pk: int) -> HttpResponse:
        try:
            message = get_object_or_404(Message, pk=pk)
            message.delete()
            logger.info(f"сообщение #{pk} удалено пользователем {request.user.email}")
            return redirect("client:messages_list")
        except Message.DoesNotExist:
            logger.warning(f"Попытка удалить несуществующее сообщение #{pk} пользователем {request.user.email}")
            return HttpResponseNotFound("Message not found")
        except Exception as exc:
            logger.error(f"Ошибка при удалении сообщения #{pk}: {exc}")
            return HttpResponseServerError("Ошибка сервера")


# Блок рассылок
@method_decorator(cache_control(public=True, max_age=3600), name='dispatch')
class MailingListView(LoginRequiredMixin, ListView):
    """
    Контроллер для просмотра списка рассылок.
    """
    model = Mailing
    template_name = "client/mailings_list.html"
    context_object_name = "mailings"

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="Менеджеры").exists():
            return Mailing.objects.all()
        return Mailing.objects.filter(owner=user)


class MailingCreateView(View):
    """
    Контроллер для добавления новых рассылок.
    """
    def get(self, request: HttpRequest) -> HttpResponse:
        form = MailingForm()
        return render(request, "client/mailing_form.html", {"form": form})

    def post(self, request: HttpRequest) -> HttpResponse:
        form = MailingForm(request.POST)
        if form.is_valid():
            mailing = form.save(commit=False)
            mailing.owner = request.user
            mailing.save()
            form.save_m2m()
            logger.info(f"Создана рассылка #{mailing.pk} пользователем {request.user.email}")
            return redirect("client:mailings_list")
        return render(request, "client/mailing_form.html", {"form": form})


class MailingSendView(View):
    """
    Контроллер для запуска рассылки.
    """
    def post(self, request: HttpRequest, pk: int) -> HttpResponse:
        try:
            mailing = get_object_or_404(Mailing, pk=pk)
            send_mailing(mailing)
            messages.success(request, "Рассылка запущена. Попытки отправки зафиксированы.")
            logger.info(f"Рассылка #{mailing.pk} запущена пользователем {request.user.email}")
            return redirect("client:mailing_stats", pk=mailing.pk)
        except Mailing.DoesNotExist:
            logger.warning(f"Попытка запустить несуществующую рассылку #{pk} пользователем {request.user.email}")
            return HttpResponseNotFound("Mailing not found")
        except Exception as exc:
            logger.error(f"Ошибка при запуске рассылки #{pk}: {exc}")
            return HttpResponseServerError("Ошибка сервера")


class MailingStatsView(DetailView):
    """
    Контроллер для статистики по попыткам рассылки.
    """
    model = Mailing
    template_name = "client/mailing_stats.html"
    context_object_name = "mailing"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        attempts = Attempt.objects.filter(mailing=self.object)
        context["attempts"] = attempts
        context["success_count"] = attempts.filter(status="success").count()
        context["error_count"] = attempts.filter(status="error").count()
        context["total_count"] = attempts.count()
        return context


class MailingUpdateView(View):
    """
    Контроллер для редактирования рассылок.
    """
    def get(self, request: HttpRequest, pk: int) -> HttpResponse:
        mailing = get_object_or_404(Mailing, pk=pk)
        form = MailingForm(instance=mailing)
        return render(request, "client/mailing_form.html", {"form": form})

    def post(self, request: HttpRequest, pk: int) -> HttpResponse:
        mailing = get_object_or_404(Mailing, pk=pk)
        form = MailingForm(request.POST, instance=mailing)
        if form.is_valid():
            form.save()
            logger.info(f"Рассылка #{mailing.pk} изменена пользователем {request.user.email}")
            return redirect("client:mailings_list")
        return render(request, "client/mailing_form.html", {"form": form})


class MailingDeleteView(View):
    """
    Контроллер для удаления рассылок.
    """
    def get(self, request: HttpRequest, pk: int) -> HttpResponse:
        mailing = get_object_or_404(Mailing, pk=pk)
        return render(request, "client/mailing_confirm_delete.html", {"mailing": mailing})

    def post(self, request: HttpRequest, pk: int) -> HttpResponse:
        try:
            mailing = get_object_or_404(Mailing, pk=pk)
            mailing.delete()
            logger.info(f"Рассылка #{pk} удалена пользователем {request.user.email}")
            return redirect("client:mailings_list")
        except Mailing.DoesNotExist:
            logger.warning(f"Попытка удалить несуществующую рассылку #{pk} пользователем {request.user.email}")
            return HttpResponseNotFound("Mailing not found")
        except Exception as exc:
            logger.error(f"Ошибка при удалении рассылки #{pk}: {exc}")
            return HttpResponseServerError("Ошибка сервера")


@login_required
def mailing_report(request: HttpRequest) -> None:
    """
    Страница с отчетом по рассылкам текущего пользователя.
    """
    user_id: str = request.user.id
    cache_key: str = f"отчет_об_отправке_{user_id}"
    report: dict = cache.get(cache_key)
    if report is None:
        mailings = Mailing.objects.filter(owner=request.user)
        attempts = Attempt.objects.filter(mailing__owner=request.user)
        report = {
            "mailing": mailings,
            "attempts": attempts,
            "success_count": attempts.filter(status="success").count(),
            "error_count": attempts.filter(status="error").count(),
        }
        cache.set(cache_key, report, 300)
    return render(request, "client/mailing_report.html", report)


# Блок попытки рассылок
class AttemptListView(ListView):
    """
    Контроллер для просмотра списка попыток рассылки.
    """
    model = Attempt
    template_name = "client/attempts_list.html"
    context_object_name = "attempts"


class AttemptDetailView(DetailView):
    """
    Контроллер для просмотра попытки рассылки.
    """
    model = Attempt
    template_name = "client/attempt_detail.html"
    context_object_name = "attempt"


class AttemptDeleteView(DeleteView):
    """
    Контроллер для удаления попытки рассылки.
    """
    model = Attempt
    template_name = "client/attempt_confirm_delete.html"
    success_url = "/attempts/"
