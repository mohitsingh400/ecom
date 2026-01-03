from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Inventory
from products.models import Product
from .serializers import InventorySerializer, InventoryStockCheckSerializer


class InventoryListView(generics.ListAPIView):
    """List all inventory items. Optionally filter by region or product."""
    queryset = Inventory.objects.select_related('product').all()
    serializer_class = InventorySerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = Inventory.objects.select_related('product').all()
        region = self.request.query_params.get('region', None)
        product_id = self.request.query_params.get('product_id', None)
        
        if region:
            queryset = queryset.filter(region=region)
        if product_id:
            queryset = queryset.filter(product_id=product_id)
        
        return queryset


@api_view(['GET'])
@permission_classes([AllowAny])
def check_stock(request, product_id, region):
    """Check stock level for a specific product in a region."""
    try:
        product = Product.objects.get(product_id=product_id)
        inventory = Inventory.objects.get(product=product, region=region)
        
        serializer = InventoryStockCheckSerializer({
            'product_id': product.product_id,
            'product_name': product.name,
            'region': inventory.region,
            'stock_level': inventory.stock_level,
            'available': inventory.stock_level > 0,
        })
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Product.DoesNotExist:
        return Response(
            {'error': 'Product not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    except Inventory.DoesNotExist:
        return Response(
            {
                'product_id': product_id,
                'product_name': product.name if 'product' in locals() else 'Unknown',
                'region': region,
                'stock_level': 0,
                'available': False,
            },
            status=status.HTTP_200_OK
        )

