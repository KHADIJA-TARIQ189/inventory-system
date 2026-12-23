from django.core.validators import MinValueValidator
from django.db import models

CATEGORIES = [(c, c) for c in ("Electronics", "Furniture", "Stationery", "Accessories")]
LOW_STOCK = 10


class Product(models.Model):
    name = models.CharField("Product name", max_length=100)
    category = models.CharField(max_length=30, choices=CATEGORIES)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2,
                                     validators=[MinValueValidator(0)])
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.name

    @property
    def status(self):
        """Returns (label, Bootstrap badge classes)."""
        if self.quantity == 0:
            return "Out of Stock", "text-bg-danger"
        if self.quantity <= LOW_STOCK:
            return "Low Stock", "text-bg-warning"
        return "In Stock", "text-bg-success"
