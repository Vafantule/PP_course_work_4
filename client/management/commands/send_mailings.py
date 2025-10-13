import logging

from django.core.management.base import BaseCommand

from client.models import Mailing
from client.services import send_mailing

logger = logging.getLogger('client')


class Command(BaseCommand):
    """
    Команда для запуска рассылок.
    """
    def handle(self, *args, **options) -> None:
        mailings = Mailing.objects.filter(status="created")
        for mailing in mailings:
            try:
                send_mailing(mailing)
                logger.info(f"Рассылка {mailing.pk} успешно запущена.")
                self.stdout.write(f"Рассылка {mailing.pk} запущена.")
            except Exception as exc:
                logger.error(f"Ошибка запуска рассылки {mailing.pk}: {exc}")
                self.stdout.write(self.style.ERROR(f"Ошибка рассылки {mailing.pk}: {exc}"))
