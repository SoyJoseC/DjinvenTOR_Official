from django.db import models
from django.contrib.auth.models import User

# Create your models here.
CATEGORY = (
    ('Stationary','Stationary'),
    ('Electronics','Electronics'),
    ('Food','Food'),
    ('Cosmetics', 'Cosmetics'),
)

STORE = (
    ('Arnos Vale','Arnos Vale'),
    ('Kingstown','Kingstown'),
    ('N/A', 'N/A')
   
)

class Info(models.Model):
    general = models.TextField(max_length=2000, blank=True, null=True)

class Product(models.Model):
    name = models.CharField(max_length=100, null=True)
    category = models.CharField(max_length=20,choices=CATEGORY,null=True)
    quantity = models.PositiveBigIntegerField(null=True)
    store = models.CharField(max_length=50, choices=STORE, default='N/A')
    description = models.TextField(max_length=500, null=True, blank=True)

    class Meta:
        verbose_name_plural = 'Staff Product'

    def __str__(self):
        return f'{self.name}-{self.quantity} {self.description}'

class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True)
    staff = models.ForeignKey(User, models.CASCADE, null=True)
    order_quantity = models.PositiveIntegerField(null=True)
    date = models.DateTimeField(auto_now_add=True)
    store = models.CharField(max_length=50, choices=STORE, default='N/A')
    class Meta:
        verbose_name_plural = 'Staff Order'

    def __str__(self):
        return f'{self.product} order by {self.staff}'



