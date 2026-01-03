from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Admin configuration for Product model."""
    list_display = ('product_id', 'name', 'price', 'region', 'created_at')
    list_filter = ('region', 'created_at')
    search_fields = ('name', 'region')
    ordering = ('-created_at',)
    readonly_fields = ('product_id', 'created_at')

