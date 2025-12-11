from django.contrib import admin
from .models import Products,category,CartModel
# Register your models here.
class ProductAdminModel(admin.ModelAdmin):
    list_display = ['product_name','product_category','product_price','product_desc']
admin.site.register(Products,ProductAdminModel)

class category_admin(admin.ModelAdmin):
    list_display = ['category_name']
admin.site.register(category,category_admin)


class CartAdmin(admin.ModelAdmin):
    list_display = ['product_name','product_price','product_desc']
admin.site.register(CartModel,CartAdmin)