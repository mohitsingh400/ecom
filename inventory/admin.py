from django.contrib import admin
from .models import Inventory


@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    """Admin configuration for Inventory model."""
    list_display = ('product', 'region', 'stock_level', 'updated_at')
    list_filter = ('region', 'updated_at')
    search_fields = ('product__name', 'region')
    ordering = ('-updated_at',)
    readonly_fields = ('updated_at',)
    raw_id_fields = ('product',)

