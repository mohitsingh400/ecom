from rest_framework import serializers
from .models import Order
from users.serializers import UserSerializer
from products.serializers import ProductSerializer


class OrderSerializer(serializers.ModelSerializer):
    """Serializer for Order model."""
    user = UserSerializer(read_only=True)
    product = ProductSerializer(read_only=True)
    user_id = serializers.IntegerField(write_only=True, required=False)
    product_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = Order
        fields = (
            'order_id', 'user', 'user_id', 'product', 'product_id',
            'region', 'order_value', 'order_status', 'created_at'
        )
        read_only_fields = ('order_id', 'created_at', 'user')
    
    def validate_order_status(self, value):
        """Validate order status."""
        valid_statuses = ['success', 'failed', 'abandoned']
        if value not in valid_statuses:
            raise serializers.ValidationError(f"Order status must be one of: {', '.join(valid_statuses)}")
        return value


class OrderCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating orders."""
    product_id = serializers.IntegerField()
    
    class Meta:
        model = Order
        fields = ('product_id', 'region', 'order_value', 'order_status')
    
    def validate_order_status(self, value):
        """Validate order status."""
        valid_statuses = ['success', 'failed', 'abandoned']
        if value not in valid_statuses:
            raise serializers.ValidationError(f"Order status must be one of: {', '.join(valid_statuses)}")
        return value

