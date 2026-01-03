from rest_framework import serializers
from .models import Inventory
from products.serializers import ProductSerializer


class InventorySerializer(serializers.ModelSerializer):
    """Serializer for Inventory model."""
    product = ProductSerializer(read_only=True)
    product_id = serializers.IntegerField(write_only=True, required=False)
    
    class Meta:
        model = Inventory
        fields = ('product', 'product_id', 'region', 'stock_level', 'updated_at')
        read_only_fields = ('updated_at',)


class InventoryStockCheckSerializer(serializers.Serializer):
    """Serializer for stock check response."""
    product_id = serializers.IntegerField()
    product_name = serializers.CharField()
    region = serializers.CharField()
    stock_level = serializers.IntegerField()
    available = serializers.BooleanField()

