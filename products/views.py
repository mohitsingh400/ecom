from rest_framework import generics, permissions
from rest_framework.permissions import AllowAny
from .models import Product
from .serializers import ProductSerializer


class ProductListView(generics.ListAPIView):
    """List all products. Optionally filter by region."""
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        queryset = Product.objects.all()
        region = self.request.query_params.get('region', None)
        if region:
            queryset = queryset.filter(region=region)
        return queryset


class ProductDetailView(generics.RetrieveAPIView):
    """Retrieve a specific product."""
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    lookup_field = 'product_id'

