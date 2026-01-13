from django.contrib import admin
from .models import (
    Driver,
    Car,
    Image,
    Tariff,
    OrderStatus,
    Service,
    Order,
    OrderService,
    Payment,
    Review
)
from simple_history.admin import SimpleHistoryAdmin
from import_export.admin import ExportMixin
from .resources import OrderResource


# =========================
# INLINE-МОДЕЛИ
# =========================

class ImageInline(admin.TabularInline):
    model = Image
    extra = 1


class OrderServiceInline(admin.TabularInline):
    model = OrderService
    extra = 1


# =========================
# DRIVER
# =========================

@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'rating', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('user__username',)
    readonly_fields = ('created_at',)


# =========================
# CAR
# =========================

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('id', 'driver', 'brand', 'model', 'number')
    list_display_links = ('id', 'brand')
    search_fields = ('brand', 'model', 'number')
    inlines = [ImageInline]


# =========================
# TARIFF
# =========================

@admin.register(Tariff)
class TariffAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price')
    search_fields = ('name',)


# =========================
# ORDER STATUS
# =========================

@admin.register(OrderStatus)
class OrderStatusAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')


# =========================
# SERVICE
# =========================

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price')
    search_fields = ('name',)


# =========================
# ORDER
# =========================

@admin.register(Order)
class OrderAdmin(ExportMixin, SimpleHistoryAdmin):
    resource_class = OrderResource
    list_display = (
        'id',
        'client',
        'driver',
        'formatted_price',
        'status',
        'created_at'
    )
    list_display_links = ('id', 'client')
    list_filter = ('status', 'tariff')
    search_fields = (
        'client__username',
        'driver__user__username'
    )
    date_hierarchy = 'created_at'
    raw_id_fields = ('client', 'driver')
    inlines = [OrderServiceInline]
    readonly_fields = ('created_at',)

    @admin.display(description='Стоимость')
    def formatted_price(self, obj):
        return f'{obj.price} ₽'


# =========================
# PAYMENT
# =========================

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'method', 'status', 'paid_at')
    list_filter = ('status', 'method')
    readonly_fields = ('paid_at',)


# =========================
# REVIEW
# =========================

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'rating', 'created_at')
    list_filter = ('rating',)
    search_fields = ('comment',)
    date_hierarchy = 'created_at'
