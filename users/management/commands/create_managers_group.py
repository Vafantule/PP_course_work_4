from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission


class Command(BaseCommand):
    """
    Создание группы 'Менеджеры' с нужными правами.
    """
    def handle(self, *args, **options):
        group, created = Group.objects.get_or_create(name="Менеджеры")
        permissions_custom = Permission.objects.filter(
            content_type__app_label__in=["client", "users"],
            codename__startswith="view_"
        )
        group.permissions.set(permissions_custom)
        self.stdout.write(self.style.SUCCESS("Группа 'Менеджеры' создана."))
