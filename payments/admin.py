from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    """Admin configuration for Payment model."""
    list_display = ('payment_id', 'order', 'payment_method', 'amount', 'payment_status', 'transaction_id', 'created_at')
    list_filter = ('payment_status', 'payment_method', 'created_at')
    search_fields = ('order__order_id', 'transaction_id', 'payment_id')
    ordering = ('-created_at',)
    readonly_fields = ('payment_id', 'transaction_id', 'created_at', 'updated_at')
    raw_id_fields = ('order',)

