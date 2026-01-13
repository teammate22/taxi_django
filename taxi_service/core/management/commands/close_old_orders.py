from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta

from core.models import Order, OrderStatus


class Command(BaseCommand):
    help = 'Автоматически завершает старые заказы'

    def add_arguments(self, parser):
        parser.add_argument(
            '--days',
            type=int,
            default=7,
            help='Количество дней, после которых заказ считается старым'
        )

    def handle(self, *args, **options):
        days = options['days']
        cutoff_date = timezone.now() - timedelta(days=days)

        completed_status = OrderStatus.objects.get(name__iexact='Завершен')

        orders = Order.objects.filter(
            created_at__lt=cutoff_date
        ).exclude(
            status=completed_status
        )

        count = orders.update(status=completed_status)

        self.stdout.write(
            self.style.SUCCESS(
                f'Завершено заказов: {count}'
            )
        )
