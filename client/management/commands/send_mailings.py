from django.core.management.base import BaseCommand
from client.models import Mailing
from client.services import send_mailing


class Command(BaseCommand):
    """
    Команда для запуска рассылок.
    """
    def handle(self, *args, **options) -> None:
        mailings = Mailing.objects.filter(status="created")
        for mailing in mailings:
            send_mailing(mailing)
            self.stdout.write(f"Рассылка {mailing.pk} запущена.")
