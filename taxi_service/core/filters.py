import django_filters  # type: ignore
from .models import Order


class OrderFilter(django_filters.FilterSet):

    # 1. по статусу
    status = django_filters.NumberFilter(field_name='status')

    # 2. по тарифу
    tariff = django_filters.NumberFilter(field_name='tariff')

    # 3. цена от
    price_min = django_filters.NumberFilter(
        field_name='price', lookup_expr='gte', label='Стоимость от'
    )

    # 4. цена до
    price_max = django_filters.NumberFilter(
        field_name='price', lookup_expr='lte', label='Стоимость до'
    )

    # 5. дата создания после
    created_after = django_filters.DateFilter(
        field_name='created_at', lookup_expr='date__gte', label='Дата создания от'
    )

    class Meta:
        model = Order
        fields = [
            'status',
            'tariff',
            'price_min',
            'price_max',
            'created_after',
        ]
