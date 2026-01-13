from rest_framework import serializers
from .models import Order
from .models import OrderStatus


class OrderSerializer(serializers.ModelSerializer):

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Цена заказа должна быть больше 0")
        return value

    def validate(self, data):
        driver = data.get('driver')
        status = data.get('status')

        if driver is not None and status is not None:
            if status.name.lower() == 'создан':
                raise serializers.ValidationError(
                    "Заказ с назначенным водителем не может иметь статус 'Создан'"
                )
        return data

    def create(self, validated_data):
        # округляем цену
        validated_data['price'] = round(validated_data['price'])

        # если цена слишком высокая — меняем статус
        if validated_data['price'] > 10000:
            from .models import OrderStatus
            status, _ = OrderStatus.objects.get_or_create(name='Проверка')
            validated_data['status'] = status

        return super().create(validated_data)

    class Meta:
        model = Order
        fields = '__all__'


class OrderStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderStatus
        fields = ['id', 'name']
