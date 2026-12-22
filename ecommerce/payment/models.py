from django.db import models
from django.contrib.auth.models import User
from store.models import Product

# Create your models here.

class ShippingAddress(models.Model):
    
    full_name = models.CharField(max_length=300)
    email = models.EmailField(max_length=254)
    address1 = models.CharField(max_length=300)
    address2 = models.CharField(max_length=300)
    city = models.CharField(max_length=254)
    state = models.CharField(max_length=254, null=True, blank=True)
    zipcode = models.CharField(max_length=10, null=True, blank=True)
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    
    class Meta:
        verbose_name_plural = "Shipping Address"
        
    def __str__(self):
        return 'Shipping Address - ' + str(self.id)
    
class Order(models.Model):
    pass