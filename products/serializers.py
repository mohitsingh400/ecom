from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    """Serializer for Product model."""
    
    class Meta:
        model = Product
        fields = ('product_id', 'name', 'price', 'region', 'created_at')
        read_only_fields = ('product_id', 'created_at')

