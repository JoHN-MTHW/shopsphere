from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('add',views.add,name='add'),
    path('cart',views.cart,name='cart'),
    path('add_cart/<int:pk>',views.add_cart,name='add_cart'),
]
