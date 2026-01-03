from django.db import models
from products.models import Product


class Inventory(models.Model):
    """Inventory model matching the INVENTORY table schema."""
    
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='inventory_items',
        db_column='product_id'
    )
    region = models.CharField(max_length=100)
    stock_level = models.IntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'inventory'
        unique_together = [['product', 'region']]
        indexes = [
            models.Index(fields=['product', 'region']),
            models.Index(fields=['region']),
            models.Index(fields=['updated_at']),
        ]
        verbose_name_plural = 'Inventories'
    
    def __str__(self):
        return f"{self.product.name} - {self.region}: {self.stock_level}"

