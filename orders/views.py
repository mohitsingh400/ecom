from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Order
from products.models import Product
from inventory.models import Inventory
from .serializers import OrderSerializer, OrderCreateSerializer


class OrderCreateView(generics.CreateAPIView):
    """Create a new order."""
    serializer_class = OrderCreateSerializer
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        """Create order with current user."""
        product_id = serializer.validated_data['product_id']
        region = serializer.validated_data['region']
        order_value = serializer.validated_data['order_value']
        
        product = get_object_or_404(Product, product_id=product_id)
        
        # Check inventory
        try:
            inventory = Inventory.objects.get(product=product, region=region)
            if inventory.stock_level <= 0:
                serializer.validated_data['order_status'] = 'failed'
        except Inventory.DoesNotExist:
            serializer.validated_data['order_status'] = 'failed'
        
        # Create order
        order = serializer.save(
            user=self.request.user,
            product=product
        )
        
        # Update inventory if order is successful
        if order.order_status == 'success':
            try:
                inventory = Inventory.objects.get(product=product, region=region)
                if inventory.stock_level > 0:
                    inventory.stock_level -= 1
                    inventory.save()
                else:
                    order.order_status = 'failed'
                    order.save()
            except Inventory.DoesNotExist:
                order.order_status = 'failed'
                order.save()
        
        return order
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order = self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(
            OrderSerializer(order).data,
            status=status.HTTP_201_CREATED,
            headers=headers
        )


class OrderListView(generics.ListAPIView):
    """List orders for the current user."""
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).select_related('product', 'user')


class OrderDetailView(generics.RetrieveAPIView):
    """Retrieve a specific order."""
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'order_id'
    
    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).select_related('product', 'user')


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def order_status(request, order_id):
    """Get order status."""
    order = get_object_or_404(Order, order_id=order_id, user=request.user)
    return Response({
        'order_id': order.order_id,
        'order_status': order.order_status,
        'created_at': order.created_at,
    }, status=status.HTTP_200_OK)

