from datetime import timezone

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
