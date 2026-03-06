from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)  
    description = models.TextField(blank=True, null=True) 
    created_at = models.DateTimeField(auto_now_add=True)  

    def __str__(self):
        return self.name
    


class Product(models.Model):
    name = models.CharField(max_length=150)  # Product name
    sku = models.CharField(max_length=50, unique=True)  # Unique SKU/ID
    category = models.ForeignKey(
        'Category', 
        on_delete=models.CASCADE, 
        related_name='products'
    )  # Link to Category
    description = models.TextField(blank=True, null=True)
    quantity = models.PositiveIntegerField(default=0)  # Current stock
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Price per unit
    low_stock_threshold = models.PositiveIntegerField(default=5)  # Alert threshold
    created_at = models.DateTimeField(auto_now_add=True)  # When added
    updated_at = models.DateTimeField(auto_now=True)      # When updated

    def __str__(self):
        return f"{self.name} ({self.sku})"

    
@property
def is_low_stock(self):
    return self.quantity <= self.low_stock_threshold

