from django.contrib import admin
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """Admin configuration for Order model."""
    list_display = ('order_id', 'user', 'product', 'region', 'order_value', 'order_status', 'created_at')
    list_filter = ('order_status', 'region', 'created_at')
    search_fields = ('user__username', 'product__name', 'order_id')
    ordering = ('-created_at',)
    readonly_fields = ('order_id', 'created_at')
    raw_id_fields = ('user', 'product')

