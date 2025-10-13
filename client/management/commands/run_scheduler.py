import logging
from typing import Any

from apscheduler.schedulers.background import BackgroundScheduler
from django.core.management.base import BaseCommand
from django.utils import timezone
from django_apscheduler.jobstores import DjangoJobStore

from client.models import Mailing
from client.services import send_mailing

logger = logging.getLogger(__name__)


def send_scheduled_mailing() -> None:
    """
    Отправляет все рассылки, по времени отправки и статус не 'completed'.
    """
    mailings = Mailing.objects.filter(status__in=["created", "launched"])
    for mailing in mailings:
        try:
            if mailing.start_time <= timezone.now() <= mailing.end_time:
                send_mailing(mailing)
                mailing.status = "completed"
                mailing.save()
                logger.info(f"Рассылка {mailing.pk} успешно отправлена.")
        except Exception as exc:
            logger.error(f"Ошибка при отправке рассылки {mailing.pk}: {exc}")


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
        logger.info("Планировщик запущен. Для остановки используйте CTRL+C.")
        try:
            scheduler.start()
        except KeyboardInterrupt:
            logger.info("Планировщик остановлен.")
            scheduler.shutdown()
