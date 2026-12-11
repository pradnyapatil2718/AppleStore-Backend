from django.urls import path
from . import views

urlpatterns = [
    path('orderdetails/',views.orderdetail_list),
    path('orderdetails/<int:id>/',views.orderdetails_details)
]