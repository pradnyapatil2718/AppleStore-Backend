from django.urls import path
from . import  views

urlpatterns = [
    path('cart/', views.cart_list),
    path('cart/<int:id>/',views.cart_detail),
path('cart/clear/<int:customer_id>/', views.clear_cart),
]