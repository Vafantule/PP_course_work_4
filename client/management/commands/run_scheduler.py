from typing import Any
from apscheduler.schedulers.background import BackgroundScheduler
from django.utils import timezone
from django_apscheduler.jobstores import DjangoJobStore
from django.core.management.base import BaseCommand
from client.models import Mailing
from client.services import send_mailing


def send_scheduled_mailing() -> None:
    """
    Отправляет все рассылки, по времени отправки и статус не 'completed'.
    """
    mailings = Mailing.objects.filter(status__in=["created", "launched"])
    for mailing in mailings:
        if mailing.start_time <= timezone.now() <= mailing.end_time:
            send_mailing(mailing)
            mailing.status = "completed"
            mailing.save()


class Command(BaseCommand):
    """
    Команда для запуска планировщика рассылок.
    """
    def handle(self, *args: Any, **options: Any) -> None:
        scheduler = BackgroundScheduler(timezone="Asia/Yekaterinburg")
        scheduler.add_jobstore(DjangoJobStore(), "default")
        scheduler.add_job(
            send_scheduled_mailing,
            "interval",
            minutes=1,
            name="send_scheduled_mailing",
            jobstore="default",
            replace_existing=True
        )
        try:
            scheduler.start()
        except KeyboardInterrupt:
            scheduler.shutdown()
