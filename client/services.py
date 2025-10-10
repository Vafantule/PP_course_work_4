import logging

from django.conf import settings
from django.core.mail import send_mail
from django.utils import timezone

from .models import Attempt, Mailing


logger = logging.getLogger('client')


def send_mailing(mailing: Mailing) -> None:
    """
    Отправляет сообщения всем получателям рассылки и сохраняет попытки.
    """
    recipients = mailing.recipients.all()
    subject = mailing.message.subject
    body = mailing.message.body
    from_email: str = getattr(settings, "EMAIL_HOST_USER")

    for recipient in recipients:
        try:
            send_mail(
                subject=subject,
                message=body,
                from_email=from_email,
                recipient_list=[recipient.email],
                fail_silently=False,
            )
            Attempt.objects.create(
                mailing=mailing,
                recipient=recipient,
                status="success",
                timestamp=timezone.now(),
                server_response="Письмо успешно отправлено."
            )
            logger.info(f"Письмо успешно отправлено на {recipient.email} для рассылки #{mailing.pk}")
        except Exception as error:
            Attempt.objects.create(
                mailing=mailing,
                recipient=recipient,
                status="error",
                timestamp=timezone.now(),
                server_response=str(error)
            )
            logger.error(f"Ошибка при отправке письма для рассылки #{mailing.pk} на {recipient.email}: {error}")
    logger.info(
        f"Завершена обработка рассылки #{mailing.pk}. Всего отправлено: {len(recipients)} писем."
    )
