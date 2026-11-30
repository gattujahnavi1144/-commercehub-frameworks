from django.db import models
# Create your models here.
from django.core.validators import MinValueValidator
from decimal import Decimal
 
class Product(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    price = models.DecimalField(
        max_digits=10, decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))]
    )
    stock = models.IntegerField(validators=[MinValueValidator(0)])
 
    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(price__gt=0),
                                   name="product_price_positive"),
            models.CheckConstraint(condition=models.Q(stock__gte=0),
                                   name="product_stock_nonnegative"),
        ]
 
    def __str__(self):
        return self.name
