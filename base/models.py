from django.db import models
from django.contrib.auth.models import User

class category(models.Model):
    category_name = models.CharField(max_length=100)

    def __str__(self):
        return self.category_name
    

class Products(models.Model):
    product_category = models.ForeignKey(category,on_delete=models.CASCADE)
    product_name = models.CharField(max_length=100)
    product_desc = models.CharField(max_length=100)
    product_price = models.IntegerField(default=0)
    product_image = models.ImageField(default='default.webp',upload_to='uploads')
    trending = models.BooleanField(default=0)
    offers = models.BooleanField(default=0)


class CartModel(models.Model):
    product_name = models.CharField(max_length=100)
    product_desc = models.CharField(max_length=100)
    product_price = models.IntegerField(default=0)
    product_category = models.CharField(max_length=100)
    quantity = models.IntegerField(default=1)
    total_price = models.IntegerField(default=0)
    host = models.ForeignKey(User,on_delete=models.CASCADE)
    