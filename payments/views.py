import uuid
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Payment
from orders.models import Order
from .serializers import (
    PaymentSerializer, PaymentCreateSerializer, PaymentStatusUpdateSerializer
)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def simulate_payment(request):
    """Simulate a payment for an order."""
    serializer = PaymentCreateSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    order_id = serializer.validated_data['order_id']
    payment_method = serializer.validated_data.get('payment_method', 'credit_card')
    
    # Get order and verify it belongs to the user
    order = get_object_or_404(Order, order_id=order_id, user=request.user)
    
    # Check if payment already exists
    if hasattr(order, 'payment'):
        return Response(
            {'error': 'Payment already exists for this order'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Simulate payment processing (mock logic)
    # In a real scenario, this would call a payment gateway
    import random
    payment_success = random.choice([True, True, True, False])  # 75% success rate
    
    if payment_success:
        payment_status = 'completed'
        transaction_id = f"TXN_{uuid.uuid4().hex[:16].upper()}"
    else:
        payment_status = 'failed'
        transaction_id = None
    
    # Create payment
    payment = Payment.objects.create(
        order=order,
        payment_method=payment_method,
        amount=order.order_value,
        payment_status=payment_status,
        transaction_id=transaction_id
    )
    
    # Update order status if payment failed
    if payment_status == 'failed':
        order.order_status = 'failed'
        order.save()
    
    return Response(
        PaymentSerializer(payment).data,
        status=status.HTTP_201_CREATED
    )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def payment_status(request, order_id):
    """Get payment status for an order."""
    order = get_object_or_404(Order, order_id=order_id, user=request.user)
    
    try:
        payment = Payment.objects.get(order=order)
        return Response(
            PaymentSerializer(payment).data,
            status=status.HTTP_200_OK
        )
    except Payment.DoesNotExist:
        return Response(
            {'error': 'Payment not found for this order'},
            status=status.HTTP_404_NOT_FOUND
        )


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def update_payment_status(request, payment_id):
    """Update payment status (admin or system use)."""
    payment = get_object_or_404(Payment, payment_id=payment_id)
    order = payment.order
    
    # Verify user owns the order
    if order.user != request.user and not request.user.is_staff:
        return Response(
            {'error': 'Permission denied'},
            status=status.HTTP_403_FORBIDDEN
        )
    
    serializer = PaymentStatusUpdateSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    payment.payment_status = serializer.validated_data['payment_status']
    if serializer.validated_data.get('transaction_id'):
        payment.transaction_id = serializer.validated_data['transaction_id']
    payment.save()
    
    # Update order status based on payment status
    if payment.payment_status == 'completed' and order.order_status != 'success':
        order.order_status = 'success'
        order.save()
    elif payment.payment_status == 'failed' and order.order_status != 'failed':
        order.order_status = 'failed'
        order.save()
    
    return Response(
        PaymentSerializer(payment).data,
        status=status.HTTP_200_OK
    )

