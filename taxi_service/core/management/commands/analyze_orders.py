from django.core.management.base import BaseCommand
from django.db.models import Q
from django.utils import timezone
from core.models import Order


class Command(BaseCommand):
    help = 'Анализ заказов со сложной логикой'

    def handle(self, *args, **kwargs):
        """
        Найти заказы, которые:
        (дорогие И не завершены)
        ИЛИ
        (старые И НЕ отменены)
        """

        queryset = Order.objects.filter(
            (Q(price__gt=5000) & ~Q(status__name__iexact='завершен')) |
            (Q(created_at__lt=timezone.now() - timezone.timedelta(days=7)) &
             ~Q(status__name__iexact='отменен'))
        )

        self.stdout.write(
            self.style.SUCCESS(
                f'Найдено заказов: {queryset.count()}'
            )
        )
