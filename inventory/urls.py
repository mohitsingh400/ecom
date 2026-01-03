from django.urls import path
from .views import InventoryListView, check_stock

urlpatterns = [
    path('', InventoryListView.as_view(), name='inventory-list'),
    path('check/<int:product_id>/<str:region>/', check_stock, name='check-stock'),
]

