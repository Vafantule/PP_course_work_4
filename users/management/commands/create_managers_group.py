import logging
from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission


logger = logging.getLogger("client")


class Command(BaseCommand):
    """
    Создание группы 'Менеджеры' с нужными правами.
    """
    def handle(self, *args, **options):
        try:
            group, created = Group.objects.get_or_create(name="Менеджеры")
            permissions_custom = Permission.objects.filter(
                content_type__app_label__in=["client", "users"],
                codename__startswith="view_"
            )
            group.permissions.set(permissions_custom)
            if created:
                logger.info("Группа 'Менеджеры' создана.")
            else:
                logger.info("Группа 'Менеджеры' уже существует.")
            self.stdout.write(self.style.SUCCESS("Группа 'Менеджеры' создана."))
        except Exception as exc:
            logger.error(f"Ошибка создания группы 'Менеджеры': {exc}")
            self.stdout.write(self.style.ERROR("Ошибка при создании группы 'Менеджеры'."))
