from django.db import models

class Listing(models.Model):
    CATEGORY_CHOICES = [
        ('CAR', 'Car'),
        ('HOUSE', 'House'),
        ('OTHER', 'Other'),
    ]

    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    market_value = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    url = models.URLField(unique=True)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    site_name = models.CharField(max_length=100)
    is_undervalued = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.price}"