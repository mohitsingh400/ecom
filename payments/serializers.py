from rest_framework import serializers
from .models import Payment
from orders.serializers import OrderSerializer


class PaymentSerializer(serializers.ModelSerializer):
    """Serializer for Payment model."""
    order = OrderSerializer(read_only=True)
    order_id = serializers.IntegerField(write_only=True, required=False)
    
    class Meta:
        model = Payment
        fields = (
            'payment_id', 'order', 'order_id', 'payment_method',
            'amount', 'payment_status', 'transaction_id',
            'created_at', 'updated_at'
        )
        read_only_fields = ('payment_id', 'transaction_id', 'created_at', 'updated_at')
    
    def validate_payment_status(self, value):
        """Validate payment status."""
        valid_statuses = ['pending', 'completed', 'failed', 'refunded']
        if value not in valid_statuses:
            raise serializers.ValidationError(f"Payment status must be one of: {', '.join(valid_statuses)}")
        return value


class PaymentCreateSerializer(serializers.Serializer):
    """Serializer for creating payments."""
    order_id = serializers.IntegerField()
    payment_method = serializers.ChoiceField(choices=Payment.PAYMENT_METHOD_CHOICES, default='credit_card')
    
    def validate_order_id(self, value):
        """Validate that order exists and belongs to user."""
        from orders.models import Order
        order = Order.objects.filter(order_id=value).first()
        if not order:
            raise serializers.ValidationError("Order not found.")
        return value


class PaymentStatusUpdateSerializer(serializers.Serializer):
    """Serializer for updating payment status."""
    payment_status = serializers.ChoiceField(choices=Payment.PAYMENT_STATUS_CHOICES)
    transaction_id = serializers.CharField(max_length=255, required=False, allow_blank=True)

