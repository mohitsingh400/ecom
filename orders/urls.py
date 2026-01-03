from django.urls import path
from .views import OrderCreateView, OrderListView, OrderDetailView, order_status

urlpatterns = [
    path('', OrderListView.as_view(), name='order-list'),
    path('create/', OrderCreateView.as_view(), name='order-create'),
    path('<int:order_id>/', OrderDetailView.as_view(), name='order-detail'),
    path('<int:order_id>/status/', order_status, name='order-status'),
]

