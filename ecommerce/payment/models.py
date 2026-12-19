from django.db import models

# Create your models here.

class ShippingAddress(models.Model):
    
    full_name = models.CharField(max_length=300)
    email = models.EmailField(max_length=254)