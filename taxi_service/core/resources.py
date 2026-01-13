from import_export import resources
from .models import Order


class OrderResource(resources.ModelResource):
    class Meta:
        model = Order
        fields = (
            'id',
            'client__username',
            'driver__user__username',
            'tariff__name',
            'status__name',
            'price',
            'created_at',
        )
        export_order = fields

        column_headers = {
            'id': 'ID заказа',
            'client__username': 'Клиент',
            'driver__user__username': 'Водитель',
            'tariff__name': 'Тариф',
            'status__name': 'Статус',
            'price': 'Цена',
            'created_at': 'Дата создания',
        }

    def get_export_queryset(self, request):
        """
        Экспортируем только заказы, которые не отменены
        """
        queryset = super().get_export_queryset(request)
        return queryset.exclude(status__name__iexact='Проверка')

    def dehydrate_price(self, order):
        """
        Форматируем цену с валютой
        """
        return f"{order.price} ₽"

    def get_created_at(self, order):
        """
        Форматируем дату создания
        """
        return order.created_at.strftime('%d.%m.%Y %H:%M')
