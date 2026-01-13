from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Order
from rest_framework.viewsets import ModelViewSet
from .serializers import OrderSerializer
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend  # type: ignore
from .filters import OrderFilter
from django.db.models import Q
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from django.db.models import Avg, Count
from rest_framework import status
from decimal import Decimal, InvalidOperation
from core.models import OrderStatus
from .serializers import OrderStatusSerializer


class OrderListView(ListView):
    model = Order
    template_name = 'orders/order_list.html'
    context_object_name = 'orders'


class OrderCreateView(CreateView):
    model = Order
    fields = ['client', 'driver', 'tariff', 'status', 'price']
    template_name = 'orders/order_form.html'
    success_url = reverse_lazy('order_list')


class OrderUpdateView(UpdateView):
    model = Order
    fields = ['driver', 'status', 'price']
    template_name = 'orders/order_form.html'
    success_url = reverse_lazy('order_list')


class OrderDeleteView(DeleteView):
    model = Order
    template_name = 'orders/order_confirm_delete.html'
    success_url = reverse_lazy('order_list')


class OrderViewSet(ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_class = OrderFilter
    search_fields = ['from_address', 'to_address']

    @action(detail=False, methods=['get'])
    def complex(self, request):
        """
        Возвращает заказы:
        (цена > 5000 И статус не 'Завершен')
        ИЛИ
        (созданы сегодня И НЕ отменены)
        """

        queryset = Order.objects.filter(
            (Q(price__gt=5000) & ~Q(status__name__iexact='Завершен')) |
            (Q(created_at__date=timezone.now().date()) &
             ~Q(status__name__iexact='Отменен'))
        )

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def stats(self, request):
        """
        Статистика по заказам
        """
        data = Order.objects.aggregate(
            total_orders=Count('id'),
            average_price=Avg('price')
        )

        return Response(data)

    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        """
        Завершить заказ
        """
        order = self.get_object()
        order.status_id = 4
        order.save()

        return Response(
            {'message': 'Заказ завершён'},
            status=status.HTTP_200_OK
        )

    @action(detail=False, methods=['post'])
    def cancel_cheap(self, request):
        """
        Отменить заказы дешевле указанной цены
        """
        raw_price = request.data.get('price')

        if raw_price is None:
            return Response(
                {'error': 'Поле price обязательно'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            price = Decimal(raw_price)
        except (InvalidOperation, TypeError):
            return Response(
                {'error': 'price должен быть числом'},
                status=status.HTTP_400_BAD_REQUEST
            )

        count = Order.objects.filter(price__lt=price).update(
            status=OrderStatus.objects.get(name__iexact='Отменен')
        )

        return Response(
            {'canceled_orders': count},
            status=status.HTTP_200_OK
        )


class OrderStatusViewSet(ModelViewSet):
    queryset = OrderStatus.objects.all()
    serializer_class = OrderStatusSerializer
