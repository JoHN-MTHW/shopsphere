from django.db import models
from base.models import User
# Create your models here.
class DeliveryModel(models.Model):
    username = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    delivery_address = models.CharField(max_length=200)
    phone = models.IntegerField()

