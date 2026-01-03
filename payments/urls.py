from django.urls import path
from .views import simulate_payment, payment_status, update_payment_status

urlpatterns = [
    path('simulate/', simulate_payment, name='simulate-payment'),
    path('status/<int:order_id>/', payment_status, name='payment-status'),
    path('update/<int:payment_id>/', update_payment_status, name='update-payment-status'),
]

