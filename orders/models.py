from django.db import models
from users.models import User
from products.models import Product


class Order(models.Model):
    """Order model matching the ORDERS table schema."""
    
    ORDER_STATUS_CHOICES = [
        ('success', 'Success'),
        ('failed', 'Failed'),
        ('abandoned', 'Abandoned'),
    ]
    
    order_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='orders',
        db_column='user_id'
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='orders',
        db_column='product_id'
    )
    region = models.CharField(max_length=100)
    order_value = models.DecimalField(max_digits=10, decimal_places=2)
    order_status = models.CharField(max_length=20, choices=ORDER_STATUS_CHOICES, default='success')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'orders'
        indexes = [
            models.Index(fields=['user', 'created_at']),
            models.Index(fields=['product']),
            models.Index(fields=['region']),
            models.Index(fields=['order_status']),
            models.Index(fields=['created_at']),
        ]
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Order #{self.order_id} - {self.user.username} - {self.product.name}"

